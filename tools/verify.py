#!/usr/bin/env python3
"""The one command that verifies a change: lint, registry, doc map, suites, numbers, build.

    python3 tools/verify.py         # everything, as a contributor runs it
    python3 tools/verify.py --ci    # the same, without ever building talks.db

Role: runs every offline check this repository has, in a fixed order, and
    stops at the first failure. CI (.github/workflows/tests.yml) and the daily
    refresh (tools/refresh_local.sh) call it instead of keeping their own
    lists, so the three can no longer disagree about what "verified" means.

Inputs/Outputs: reads the tree; writes nothing tracked. The last step re-runs
    sync_catalog.py and build_index.py over data/, which rewrites the derived
    files in place and must leave `git status --porcelain` empty. Locally that
    build also writes data/talks.db (git-ignored). Exit 0 when every step
    passes, 1 at the first failure. Each failure prints the step's own output
    tail, then the rule it enforces and why, in two lines: the message is the
    documentation.

Invariants:
    - Order: ruff, check_registry.py, check_docs.py (check_specs.py until it
      exists), every tools/test_*.py by glob, talks.db determinism on a fixture,
      refresh_docs.py --check, then the rebuild. Cheap and local first, so the
      usual mistake fails in seconds.
    - A new tools/test_*.py runs here without being listed anywhere: a suite
      list kept by hand in two places drifted (refresh_local.sh missed one).
    - --ci never builds talks.db (D5 of plans/retire-specs.goal.md): it takes
      half a minute and CI does not need it. The rebuild uses
      build_index.py --no-sqlite, the doc numbers are read from
      search-meta.json, and talks.db determinism is proven on a four-talk
      fixture instead. Locally both readings of the numbers are compared, so
      the CI shortcut cannot drift from `query.py --stats`.
    - The rebuild runs on a clean tree only. On a dirty tree it is skipped and
      says so: a diff there would mix the build's changes with yours.

Couplings: tools/refresh_docs.py (numbers(), main(), its RULES), tools/query.py
    stats() (the CI stand-in returns the keys numbers() reads),
    tools/test_build_index.py (write_corpus, the fixture corpus), the FULL and
    IDEM commands in plans/retire-specs.goal.md, .github/workflows/tests.yml
    (installs ruff, calls --ci), tools/refresh_local.sh (step 7).

External facts: ruff comes from PATH (CI pip-installs it; the refresh timer's
    unit puts ~/.local/bin on PATH). Python's string hash is salted per
    process unless PYTHONHASHSEED is set, so set-ordered output shows up as a
    rebuild that differs from the committed one, and as two fixture builds
    that differ under two different seeds.
"""

import argparse
import collections
import contextlib
import glob
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
TAIL_LINES = 30


class Fail(Exception):
    """A step failed; args are the output worth showing (may be empty)."""


def run(cmd: list[str], cwd: pathlib.Path = TOOLS, env: dict | None = None) -> str:
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                       env={**os.environ, **(env or {})})
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        raise Fail(f"`{' '.join(cmd)}` exited {r.returncode}\n{out}")
    return out


# ── the steps ────────────────────────────────────────────────────────────────

def ruff(_ci: bool) -> None:
    exe = shutil.which("ruff")
    if not exe:
        raise Fail("ruff is not on PATH: pip install ruff (CI and the refresh timer have it)")
    run([exe, "check", "."], cwd=ROOT)


def script(name: str, *args: str):
    def step(_ci: bool) -> None:
        run([sys.executable, name, *args])
    return step


def fixture_db(_ci: bool) -> None:
    """Build talks.db twice from the test_build_index corpus, under two hash seeds."""
    sys.path.insert(0, str(TOOLS))
    import test_build_index as tb

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        tb.write_corpus(tmp / "in")
        dbs = []
        for seed in ("1", "2"):
            out = tmp / f"out{seed}"
            code = (
                "import pathlib, sys; sys.path.insert(0, '.'); import atu; "
                f"atu.TALKS_JSON = pathlib.Path({str(tmp / 'in' / 'talks.json')!r}); "
                f"atu.TRANSCRIPTS = pathlib.Path({str(tmp / 'in' / 'transcripts')!r}); "
                "import build_index; build_index.main(sys.argv[1:])"
            )
            run([sys.executable, "-c", code, "-o", str(out), "-q"],
                env={"PYTHONHASHSEED": seed})
            dbs.append((out / "talks.db").read_bytes())
        if dbs[0] != dbs[1]:
            raise Fail(f"two builds of the same four talks gave talks.db files of "
                       f"{len(dbs[0])} and {len(dbs[1])} bytes that differ")


def meta_stats(_con=None) -> dict:
    """query.stats() as far as refresh_docs.numbers() reads it, from search-meta.json."""
    import atu

    meta = json.loads(atu.SEARCH_META.read_text(encoding="utf-8"))["talks"]
    years = collections.defaultdict(lambda: {"talks": 0, "transcripts": 0})
    for m in meta:
        years[m["y"]]["talks"] += 1
        years[m["y"]]["transcripts"] += 1 if m["w"] else 0
    return {"talks": len(meta), "transcripts": sum(1 for m in meta if m["w"]),
            "conferences": len({m["cs"] for m in meta}),
            "years": [{"year": y, **v} for y, v in years.items()]}


@contextlib.contextmanager
def numbers_from_meta():
    """Point refresh_docs at search-meta.json instead of talks.db, then restore."""
    import atu
    import query

    saved = atu.connect, query.stats
    atu.connect, query.stats = (lambda: None), meta_stats
    try:
        yield
    finally:
        atu.connect, query.stats = saved


def doc_numbers(ci: bool) -> None:
    sys.path.insert(0, str(TOOLS))
    import refresh_docs

    if not ci:
        run([sys.executable, "refresh_docs.py", "--check"])
        db = refresh_docs.numbers()
        with numbers_from_meta():
            meta = refresh_docs.numbers()
        if db != meta:
            diff = {k: (db[k], meta.get(k)) for k in db if db[k] != meta.get(k)}
            raise Fail(f"talks.db and search-meta.json count differently "
                       f"(key: (talks.db, search-meta.json)): {diff}")
        return
    buf = io.StringIO()
    with numbers_from_meta(), contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = refresh_docs.main(["--check"])
    if rc:
        raise Fail(f"refresh_docs.py --check (numbers from search-meta.json) exited {rc}\n"
                   + buf.getvalue())


def rebuild(ci: bool) -> str | None:
    dirty = run(["git", "status", "--porcelain"], cwd=ROOT)
    if dirty:
        return "skipped: the tree has uncommitted changes, so a diff would mix them with the build's"
    run([sys.executable, "sync_catalog.py"])
    run([sys.executable, "build_index.py", *(["--no-sqlite"] if ci else [])])
    changed = run(["git", "status", "--porcelain"], cwd=ROOT)
    if changed:
        lines = changed.splitlines()
        shown = lines[:TAIL_LINES - 1]
        raise Fail("\n".join(shown) + f"\n{len(lines)} path(s) changed by the rebuild"
                   + (f" (the first {len(shown)} above)" if len(lines) > len(shown) else ""))
    return None


def steps() -> list[tuple[str, object, str, str]]:
    """(name, function, rule, why) in run order."""
    docs = "check_docs.py" if (TOOLS / "check_docs.py").exists() else "check_specs.py"
    out = [
        ("ruff check .", ruff,
         "the tree passes `ruff check .` with the repository's ruff.toml",
         "lint errors are cheap to fix now and noisy in every later diff"),
        ("check_registry.py", script("check_registry.py"),
         "conferences.json and ai-conferences.md list the same conferences",
         "the registry drives enumeration and the curation notes explain it; one without the other misleads"),
        (docs, script(docs),
         "every documented path exists and every script in tools/ is documented",
         "a doc that names a missing file, or a tool nobody describes, sends the next reader the wrong way"),
    ]
    for t in sorted(glob.glob(str(TOOLS / "test_*.py"))):
        name = pathlib.Path(t).name
        out.append((name, script(name),
                    f"the offline suite {name} passes",
                    "the suites are the executable statement of each tool's behaviour; "
                    "they run by glob, so a new one needs no list"))
    out += [
        ("talks.db determinism (fixture)", fixture_db,
         "two builds of the same corpus write byte-identical talks.db files, whatever the hash seed",
         "CI never builds the real talks.db (D5), so a set-ordered or time-stamped build would go unseen"),
        ("refresh_docs.py --check", doc_numbers,
         "the counts in README.md, docs/GUIDE.md and docs/STATE.md equal the corpus's",
         "a number a reader trusts must come from the data; run `python3 tools/refresh_docs.py` to fix"),
        ("rebuild leaves the tree clean", rebuild,
         "sync_catalog.py + build_index.py reproduce the committed talks.json, talks/ and index byte for byte",
         "a hand edit to derived data is lost on the next refresh, and a nondeterministic build churns every diff"),
    ]
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ci", action="store_true",
                    help="never build talks.db: --no-sqlite rebuild, doc numbers from search-meta.json")
    args = ap.parse_args(argv)

    for name, fn, rule, why in steps():
        t0 = time.monotonic()
        try:
            note = fn(args.ci)
        except Fail as e:
            detail = str(e).strip().splitlines()
            print(f"FAIL {name}")
            for line in detail[-TAIL_LINES:]:
                print(f"     {line}")
            print(f"rule: {rule}")
            print(f"why:  {why}")
            return 1
        # A step returns a note only when it did not run (the rebuild on a dirty tree).
        print(f"{'skip' if note else 'ok  '} {name}  ({time.monotonic() - t0:.1f}s)"
              + (f"  {note}" if note else ""))
    print("verify: all passed" + (" (--ci)" if args.ci else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
