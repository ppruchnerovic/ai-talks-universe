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
      build_index.py --no-sqlite, the doc numbers are counted from talks.json
      and the transcripts with build_index's own has-a-transcript rule, and
      talks.db determinism is proven on a fixture instead, where the same
      count is checked against query.py --stats. Locally, with a current
      talks.db, both counts are compared on the real corpus too.
    - Nothing before the rebuild writes a tracked file: the doc-number check
      never lets refresh_docs rebuild a stale talks.db into data/ (that
      rewrites the browser index). Cleanliness is read once, at the start.
    - The rebuild runs only if the tree was clean at the start. Otherwise it
      is skipped and says so: a diff would mix the build's changes with yours.

Couplings: tools/refresh_docs.py (numbers(), main(), its RULES), tools/query.py
    stats() (corpus_stats returns the keys numbers() reads),
    tools/build_index.py indexed_transcript() (the has-a-transcript rule),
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
import io
import json
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import traceback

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

def ruff(_ctx) -> None:
    exe = shutil.which("ruff")
    if not exe:
        raise Fail("ruff is not on PATH: pip install ruff (CI and the refresh timer have it)")
    run([exe, "check", "."], cwd=ROOT)


def script(name: str, *args: str):
    def step(_ctx) -> None:
        run([sys.executable, name, *args])
    return step


def corpus_stats(_con=None) -> dict:
    """query.stats() as far as refresh_docs.numbers() reads it, without talks.db.

    Counted from talks.json and the transcript files with build_index's own
    rule for "has a transcript" (indexed_transcript), which is what talks.db's
    has_transcript column stores.
    """
    import atu
    import build_index

    years = collections.defaultdict(lambda: {"talks": 0, "transcripts": 0})
    confs, n, n_tr = set(), 0, 0
    for t in atu.load_talks():
        has = 1 if build_index.indexed_transcript(t["id"], t["duration_min"])[0] else 0
        n, n_tr = n + 1, n_tr + has
        confs.add(t["conference"])
        years[t["year"]]["talks"] += 1
        years[t["year"]]["transcripts"] += has
    return {"talks": n, "transcripts": n_tr, "conferences": len(confs),
            "years": sorted(({"year": y, **v} for y, v in years.items()),
                            key=lambda y: (y["year"] is None, -(y["year"] or 0)))}


@contextlib.contextmanager
def numbers_without_db():
    """Point refresh_docs at corpus_stats() instead of talks.db, then restore."""
    import atu
    import query

    saved = atu.connect, query.stats
    atu.connect, query.stats = (lambda: None), corpus_stats
    try:
        yield
    finally:
        atu.connect, query.stats = saved


# Run in a fresh interpreter with atu's paths pointed at a fixture corpus.
FIXTURE_PRELUDE = (
    "import pathlib, sys; sys.path.insert(0, '.'); import atu; "
    "atu.TALKS_JSON = pathlib.Path(sys.argv[1]) / 'talks.json'; "
    "atu.TRANSCRIPTS = pathlib.Path(sys.argv[1]) / 'transcripts'; "
)
FIXTURE_BUILD = FIXTURE_PRELUDE + "import build_index; build_index.main(sys.argv[2:])"
FIXTURE_STATS = FIXTURE_PRELUDE + (
    "import json, sqlite3, query, verify; "
    "db = query.stats(sqlite3.connect(sys.argv[2])); ours = verify.corpus_stats(); "
    "keys = ('talks', 'transcripts', 'conferences', 'years'); "
    "a, b = ({k: d[k] for k in keys} for d in (db, ours)); "
    "a == b or sys.exit('talks.db ' + json.dumps(a) + '\\nverify   ' + json.dumps(b)); "
    # Pinned, so a rule that calls every talk transcribed (or none) on both
    # sides cannot pass: 6 talks, 4 indexed transcripts (one held back, one absent).
    "(a['talks'], a['transcripts']) == (6, 4) or "
    "sys.exit(f'expected 6 talks, 4 transcripts; got {a[\"talks\"]}, {a[\"transcripts\"]}')"
)


def fixture_db(_ctx) -> None:
    """Build talks.db twice from a fixture under two hash seeds; count it both ways.

    The corpus is test_build_index's four talks (three transcripts, one talk
    without) plus two: one whose transcript has no word_count, the case where
    the browser's `w` and talks.db disagree, and one held back below the wpm
    floor. So the count must tell present, absent and held back apart.
    """
    sys.path.insert(0, str(TOOLS))
    import atu
    import test_build_index as tb

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        corpus = tmp / "in"
        tb.write_corpus(corpus)
        doc = json.loads((corpus / "talks.json").read_text(encoding="utf-8"))
        doc["talks"] += [tb.talk("eeeeeeeeeee", "No word count", "A transcript without one."),
                         tb.talk("fffffffffff", "Held back", "Ten words in an hour.",
                                 duration_min=60, duration_s=3600)]
        doc["count"] = len(doc["talks"])
        atu.write_json(corpus / "talks.json", doc)
        extra = tb.transcript("eeeeeeeeeee", tb.SPOKEN * 10)
        del extra["word_count"]
        atu.write_json(corpus / "transcripts" / "eeeeeeeeeee.json", extra)
        atu.write_json(corpus / "transcripts" / "fffffffffff.json",
                       tb.transcript("fffffffffff", tb.SPOKEN[:10]))
        dbs = []
        for seed in ("1", "2"):
            out = tmp / f"out{seed}"
            run([sys.executable, "-c", FIXTURE_BUILD, str(corpus), "-o", str(out), "-q"],
                env={"PYTHONHASHSEED": seed})
            dbs.append((out / "talks.db").read_bytes())
        if dbs[0] != dbs[1]:
            raise Fail(f"two builds of the same fixture gave talks.db files of "
                       f"{len(dbs[0])} and {len(dbs[1])} bytes that differ")
        try:
            run([sys.executable, "-c", FIXTURE_STATS, str(corpus), str(tmp / "out1" / "talks.db")])
        except Fail as e:
            raise Fail(f"{e}\nthe count --ci uses (corpus_stats) differs from query.py --stats "
                       f"on the fixture") from None


def doc_numbers(ctx) -> str | None:
    """refresh_docs.py --check, never rebuilding talks.db into data/.

    A stale or missing talks.db would make refresh_docs rebuild it, and that
    rewrites the tracked browser index before the rebuild step looks at it.
    So the numbers come from corpus_stats(); with a current talks.db (never
    under --ci) refresh_docs's check also runs on it, opened read-only, and
    the two counts must agree.
    """
    sys.path.insert(0, str(TOOLS))
    import atu
    import refresh_docs

    buf = io.StringIO()
    with numbers_without_db(), contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = refresh_docs.main(["--check"])
        ours = None if ctx.ci else refresh_docs.numbers()
    if rc:
        raise Fail(f"refresh_docs.py --check (numbers counted without talks.db) exited {rc}\n"
                   + buf.getvalue())
    if ctx.ci:
        return None
    why = atu.db_stale()
    if why:
        return f"talks.db not compared ({why}); counted from the corpus files"
    # Read-only, and not through atu.connect(): that re-checks staleness and
    # would rebuild talks.db (and the tracked browser index) if a transcript
    # landed since the check above.
    real_connect = atu.connect
    atu.connect = lambda: sqlite3.connect(f"file:{atu.TALKS_DB}?mode=ro", uri=True)
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            rc = refresh_docs.main(["--check"])
            db = refresh_docs.numbers()
    finally:
        atu.connect = real_connect
    if rc:
        raise Fail(f"refresh_docs.py --check (numbers from talks.db) exited {rc}\n"
                   + buf.getvalue())
    if db != ours:
        diff = {k: (db[k], ours.get(k)) for k in db if db[k] != ours.get(k)}
        raise Fail(f"talks.db and the corpus files count differently "
                   f"(key: (talks.db, corpus)): {diff}")
    return None


def rebuild(ctx) -> str | None:
    if not ctx.clean_at_start:
        return "skipped: the tree had uncommitted changes, so a diff would mix them with the build's"
    dirty = run(["git", "status", "--porcelain"], cwd=ROOT)
    if dirty:
        raise Fail(f"{dirty}\nthe checks before the rebuild changed tracked files")
    run([sys.executable, "sync_catalog.py"])
    run([sys.executable, "build_index.py", *(["--no-sqlite"] if ctx.ci else [])])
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
         "the tree passes `ruff check .` configured in pyproject.toml",
         "lint errors are cheap to fix now and noisy in every later diff"),
        ("check_registry.py", script("check_registry.py"),
         "conferences.json and ai-conferences.md list the same conferences",
         "the registry drives enumeration and the curation notes explain it; one without the other misleads"),
        (docs, script(docs),
         "every documented path exists and every script in tools/ is documented",
         "a doc that names a missing file, or a tool nobody describes, sends the next reader the wrong way"),
    ]
    # Path.glob, not glob.glob on a string: a checkout path holding [ or * would
    # otherwise match nothing and run no suite at all.
    suites = sorted(p.name for p in TOOLS.glob("test_*.py"))
    if not suites:
        raise SystemExit(f"verify.py: no tools/test_*.py found under {TOOLS}")
    for name in suites:
        out.append((name, script(name),
                    f"the offline suite {name} passes",
                    "the suites are the executable statement of each tool's behaviour; "
                    "they run by glob, so a new one needs no list"))
    out += [
        ("talks.db determinism (fixture)", fixture_db,
         "two builds of the same corpus write byte-identical talks.db files, whatever the hash seed, "
         "and --ci counts its transcripts as query.py --stats does",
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
                    help="never build talks.db: --no-sqlite rebuild, doc numbers counted from the corpus files")
    args = ap.parse_args(argv)

    def at_start(ctx) -> None:
        ctx.clean_at_start = not run(["git", "status", "--porcelain"], cwd=ROOT)

    start = ("git status", at_start, "verify.py runs in a git checkout it can read",
             "the rebuild step decides what changed from `git status`; without it nothing can be compared")
    for name, fn, rule, why in [start, *steps()]:
        t0 = time.monotonic()
        try:
            note = fn(args)
        except Exception as e:  # a crash is a failure too, and gets the rule
            detail = (str(e) if isinstance(e, Fail) else traceback.format_exc()).strip().splitlines()
            print(f"FAIL {name}")
            for line in detail[-TAIL_LINES:]:
                print(f"     {line}")
            print(f"rule: {rule}")
            print(f"why:  {why}")
            return 1
        skipped = bool(note) and note.startswith("skipped")
        print(f"{'skip' if skipped else 'ok  '} {name}  ({time.monotonic() - t0:.1f}s)"
              + (f"  {note}" if note else ""))
    print("verify: all passed" + (" (--ci)" if args.ci else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
