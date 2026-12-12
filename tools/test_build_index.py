#!/usr/bin/env python3
"""Offline checks for build_index.py --no-sqlite, on a four-talk corpus.

CI never builds talks.db (D5 of plans/retire-specs.goal.md): it only needs the
browser half, search-meta.json and tindex/. `--no-sqlite` must therefore write
exactly what a full build writes for that half, byte for byte, and no database
at all; and since `n` only means the same thing in both halves when they come
from one build, it must not leave a talks.db from an earlier build beside them.

The corpus is written to a temporary directory here, so the test reads nothing
in data/ and writes nothing outside the temporary directory. Each build runs in
its own interpreter, because build_index keeps per-run state in module globals
(HELD_BACK) and its paths in atu's.

    cd tools && python3 test_build_index.py
"""

import pathlib
import sqlite3
import subprocess
import sys
import tempfile

sys.path.insert(0, ".")
import atu

TOOLS = pathlib.Path(__file__).resolve().parent
FAILS = []


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  {extra}" if extra and not cond else ""))
    if not cond:
        FAILS.append(name)


def talk(vid, title, desc, **kw):
    t = {
        "id": vid, "video_id": vid, "slug": vid.lower(), "title": title,
        "description": desc, "speakers": ["Ada Example"], "conference": "aie",
        "conference_name": "AI Engineer", "conference_site": "https://example.org",
        "category": "practitioner", "edition": "2026", "year": 2026,
        "channel": "Example", "tags": ["agents", "evals"], "duration_min": 20,
        "duration_s": 1200, "published_at": "2026-01-02",
        "url": f"https://www.youtube.com/watch?v={vid}",
        "youtube_url": f"https://www.youtube.com/watch?v={vid}",
        "page_url": None, "source_url": None, "availability": "public",
        "priority": 1, "has_details": False, "topics": [],
    }
    t.update(kw)
    return t


def transcript(vid, words, timing="exact", language="en"):
    lines = [" ".join(words[i:i + 6]) for i in range(0, len(words), 6)]
    return {"video_id": vid, "language": language, "timing": timing,
            "word_count": len(words),
            "segments": [{"start": 3.0 * i, "duration": 3.0, "text": s}
                         for i, s in enumerate(lines)]}


SPOKEN = ("spec driven development means the agent reads the spec before it "
          "writes code and the evaluation harness checks every change").split()


def write_corpus(root: pathlib.Path) -> None:
    talks = [
        talk("aaaaaaaaaaa", "Spec driven development with agents",
             "How agents read a spec. " * 20, topics=atu.TOPIC_NAMES[:1]),
        talk("bbbbbbbbbbb", "Evaluation harnesses in practice",
             "Evals for retrieval augmented generation.", tags=["rag"]),
        talk("ccccccccccc", "A talk with no transcript", "Nothing fetched yet."),
        talk("iq-ddddddddd", "An InfoQ talk", "Prose transcript, estimated timing.",
             youtube_url=None, url="https://www.infoq.com/presentations/x/"),
    ]
    atu.write_json(root / "talks.json", {"count": len(talks), "talks": talks})
    tr = root / "transcripts"
    atu.write_json(tr / "aaaaaaaaaaa.json", transcript("aaaaaaaaaaa", SPOKEN * 30))
    atu.write_json(tr / "bbbbbbbbbbb.json",
                   transcript("bbbbbbbbbbb", SPOKEN[::-1] * 20, language="de"))
    atu.write_json(tr / "iq-ddddddddd.json",
                   transcript("iq-ddddddddd", SPOKEN * 15, timing="estimated"))


def build(root: pathlib.Path, out: pathlib.Path, *flags: str) -> subprocess.CompletedProcess:
    code = (
        "import pathlib, sys; sys.path.insert(0, '.'); import atu; "
        f"atu.TALKS_JSON = pathlib.Path({str(root / 'talks.json')!r}); "
        f"atu.TRANSCRIPTS = pathlib.Path({str(root / 'transcripts')!r}); "
        "import build_index; build_index.main(sys.argv[1:])"
    )
    return subprocess.run([sys.executable, "-c", code, "-o", str(out), *flags],
                          cwd=TOOLS, capture_output=True, text=True)


def files(d: pathlib.Path) -> dict[str, bytes]:
    return {str(p.relative_to(d)): p.read_bytes() for p in sorted(d.rglob("*")) if p.is_file()}


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        write_corpus(tmp / "in")
        full, lean = tmp / "full", tmp / "lean"

        r = build(tmp / "in", full)
        check("full build exits 0", r.returncode == 0, r.stderr[-400:])
        check("full build writes talks.db", (full / "talks.db").is_file())
        if (full / "talks.db").is_file():
            con = sqlite3.connect(full / "talks.db")
            n = con.execute("SELECT count(*) FROM talks").fetchone()[0]
            tr = con.execute("SELECT count(*) FROM talks WHERE has_transcript").fetchone()[0]
            ver = con.execute("PRAGMA user_version").fetchone()[0]
            con.close()
            check("full build: four talks, three transcripts", (n, tr) == (4, 3), f"{n}, {tr}")
            check("full build stamps the schema version", ver == atu.DB_SCHEMA_VERSION, str(ver))
        check("full build writes search-meta.json", (full / "search-meta.json").is_file())
        check("full build writes tindex/_manifest.json",
              (full / "tindex" / "_manifest.json").is_file())

        # A database left over from an earlier build: --no-sqlite must not keep it
        # next to a browser index it was not built with.
        lean.mkdir()
        (lean / "talks.db").write_bytes(b"left over from another build")
        r = build(tmp / "in", lean, "--no-sqlite")
        check("--no-sqlite exits 0", r.returncode == 0, r.stderr[-400:])
        check("--no-sqlite writes no talks.db", not (lean / "talks.db").exists())
        check("--no-sqlite does not report a talks.db size", "talks.db" not in r.stdout
              or "not built" in r.stdout, r.stdout)

        want = {k: v for k, v in files(full).items() if k != "talks.db"}
        got = files(lean)
        check("--no-sqlite writes search-meta.json and tindex/ only",
              sorted(got) == sorted(want), f"{sorted(set(got) ^ set(want))}")
        check("search-meta.json byte-identical to the full build",
              got.get("search-meta.json") == want.get("search-meta.json"))
        same = [k for k in want if k.startswith("tindex/") and got.get(k) == want[k]]
        check("tindex/ byte-identical to the full build",
              len(same) == len([k for k in want if k.startswith("tindex/")]) > 1,
              f"{len(same)} of {len([k for k in want if k.startswith('tindex/')])}")

        r = build(tmp / "in", tmp / "quiet", "--no-sqlite", "-q")
        check("--no-sqlite -q exits 0 and prints nothing",
              r.returncode == 0 and not r.stdout, r.stdout + r.stderr[-400:])

    print(f"\n{len(FAILS)} failure(s)" if FAILS else "\nall passed")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
