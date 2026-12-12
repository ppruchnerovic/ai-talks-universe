#!/usr/bin/env python3
"""Contract checks between the tools and their consumers: SKILL.md, index.html, the site.

    cd tools && python3 test_contracts.py

Role: the executable form of the couplings that cross a domain boundary. A
    tool can pass its own suite and still break a consumer that quotes it:
    the skill names query.py and excerpt.py flags and output strings verbatim,
    index.html reads one- and two-letter keys out of search-meta.json and the
    tindex/ shards, and assemble_site.sh copies the paths the page fetches.
    Each check here fails with a message that names the consumer to edit.

Inputs/Outputs: reads .claude/skills/ai-conference-talks/SKILL.md, index.html,
    tools/assemble_site.sh and the committed data/ (talks.json,
    search-meta.json, tindex/, transcripts/), and runs the tools' --help. For
    the output strings it builds talks.db from a few committed talks in a
    temporary directory and runs query.py and excerpt.py there. Writes nothing
    outside that directory; the last check proves data/ and the tree are
    untouched. Exit 0 when every check passes, 1 otherwise.

Invariants:
    - Read-only on the repository: data/talks.db is never built or rebuilt
      here (D5 of plans/retire-specs.goal.md: CI never builds it); the CLI
      runs see a temporary corpus through atu's path globals.
    - The fixture is chosen from the committed corpus by property (an
      exact-timing English transcript, an estimated one, a re-uploaded
      title, a talk without a transcript), never by id, so a refresh that
      drops one talk does not break the suite.
    - Flags SKILL.md writes after `tools/<x>.py` must be in that tool's
      --help; a long flag in its prose must be in the --help of query.py,
      excerpt.py or fetch_transcripts.py.

Couplings: .claude/skills/ai-conference-talks/SKILL.md (flags, output strings,
    JSON keys), tools/query.py (BRIEF, render(), emit_json(), the notes in
    main()), tools/excerpt.py (print_notes(), the coverage lines),
    tools/build_index.py build_browser_index() (the search-meta and shard
    keys), index.html (boot(), loadShards(), the transcript fetch),
    tools/assemble_site.sh (the cp lines), tools/verify.py (runs this by glob).

External facts: fetch_transcripts.py refuses to start under CI or
    GITHUB_ACTIONS, --help included, so its help is read with both unset. The
    semantic layer is optional and absent in CI, so its two output strings are
    produced in a run through a stub semantic.py, never the real model.
"""

import collections
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
SKILL = ROOT / ".claude" / "skills" / "ai-conference-talks" / "SKILL.md"
SKILL_REL = "SKILL.md (.claude/skills/ai-conference-talks/SKILL.md)"
INDEX_HTML = ROOT / "index.html"
ASSEMBLE = TOOLS / "assemble_site.sh"
DATA = ROOT / "data"

sys.path.insert(0, str(TOOLS))
import atu  # noqa: E402
import build_index  # noqa: E402
import query  # noqa: E402

FAILS = []


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  {extra}" if extra and not cond else ""))
    if not cond:
        FAILS.append(name)


def git_state() -> tuple[str, float | None]:
    out = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                         capture_output=True, text=True).stdout
    db = atu.TALKS_DB
    return out, (db.stat().st_mtime_ns if db.exists() else None)


STATE_BEFORE = git_state()


# ── SKILL.md → the CLI's flags ───────────────────────────────────────────────

CLI = ("query.py", "excerpt.py", "fetch_transcripts.py")
FLAG = re.compile(r"(?<![\w-])(--?[A-Za-z][\w-]*)")


def help_text(tool: str) -> str:
    env = {k: v for k, v in os.environ.items() if k not in ("CI", "GITHUB_ACTIONS")}
    r = subprocess.run([sys.executable, tool, "--help"], cwd=TOOLS, env=env,
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def options(help_out: str) -> set[str]:
    """The option strings argparse lists, from the invocation column only.

    Not every `--x` in the text: a flag another flag's help mentions
    ("--brief is a preset of these") would otherwise survive its own rename.
    """
    out = set()
    for line in help_out.splitlines():
        m = re.match(r"\s{2}(-\S.*?)(?:\s{2,}|$)", line)
        if m:
            out |= {w for w in FLAG.findall(m.group(1)) if not w.isupper()}
    return out


HELP = {t: help_text(t) for t in CLI}
FLAGS = {t: options(h) for t, h in HELP.items()}
for t in CLI:
    check(f"{t} --help runs", bool(HELP[t]), "no help text: every flag check below is void")

skill = SKILL.read_text(encoding="utf-8")
fences = re.findall(r"^```[a-z]*\n(.*?)^```", skill, flags=re.S | re.M)
prose = re.sub(r"^```[a-z]*\n.*?^```", "", skill, flags=re.S | re.M)
spans = re.findall(r"`([^`\n]+)`", prose)


def commands(text: str):
    """(tool, args) for every `tools/<x>.py ...` or `<x>.py ...` in text."""
    for line in text.splitlines():
        try:
            words = shlex.split(line, comments=True)
        except ValueError:
            continue
        tool, args = None, []
        for w in words + ["|"]:
            if w in ("|", "&&", ";") or w.endswith(".py") or w.endswith(".sh"):
                if tool:
                    yield tool, args
                name = pathlib.PurePath(w).name
                tool, args = (name if name in CLI else None), []
            elif tool:
                args.append(w)


cited = collections.defaultdict(set)   # (tool, flag) -> where
for where, text in [("a code block", "\n".join(fences)), ("an inline command", "\n".join(spans))]:
    for tool, args in commands(text):
        for a in args:
            if a.startswith("-") and not re.fullmatch(r"-\d.*", a):
                cited[(tool, a.split("=")[0])].add(where)

for (tool, flag), where in sorted(cited.items()):
    check(f"SKILL.md runs `{tool} {flag}` and {tool} has it", flag in FLAGS[tool],
          f"{flag} is not in `{tool} --help`: rename it back, or edit {SKILL_REL} "
          f"({', '.join(sorted(where))}) in the same change")

# Prose flags belong to the tool the section is about, plus any tool the
# paragraph names; a flag must be in one of those tools' --help, so a rename in
# query.py is not hidden by fetch_transcripts.py having a flag of that name.
SECTION_TOOLS = (           # heading prefix -> the tool(s) its prose is about
    ("## Know what the corpus", {"query.py"}),
    ("## How to answer", {"query.py"}),
    ("### 1. Find the talks", {"query.py"}),
    ("### 2. Read what", {"excerpt.py"}),
    ("### The optional semantic layer", {"query.py"}),
    ("### 3. Synthesize", {"excerpt.py"}),
    ("### What a question should cost", {"query.py", "excerpt.py"}),
    ("### Fetching what is missing", {"fetch_transcripts.py"}),
)
owner, prose_flags = {"query.py"}, {}
for block in re.split(r"\n\s*\n", prose):
    head = block.lstrip()
    for prefix, tools in SECTION_TOOLS:
        if head.startswith(prefix):
            owner = tools
    named = {t for t in CLI if t in block}
    for flag in re.findall(r"(?<![\w-])(--[a-z][a-z-]*)", block):
        prose_flags.setdefault(flag, []).append(owner | named)
headings = re.findall(r"^#{2,3} .*", prose, flags=re.M)
check("SKILL.md's sections are the ones the flag ownership names",
      all(any(h.startswith(p) for h in headings) for p, _ in SECTION_TOOLS),
      f"a heading of {SKILL_REL} changed; update SECTION_TOOLS here")
for flag, owners in sorted(prose_flags.items()):
    bad = [sorted(o) for o in owners if not any(flag in FLAGS[t] for t in o)]
    check(f"SKILL.md names {flag} where its tool has it", not bad,
          f"{flag} is in no --help of {bad[0] if bad else ''}: rename it back, or edit {SKILL_REL}")
check("SKILL.md cites flags at all", len(cited) >= 12 and len(prose_flags) >= 30,
      f"{len(cited)} command flags, {len(prose_flags)} prose flags: the parse of {SKILL_REL} broke")

m = re.search(r"--sort ([a-z|]+)", skill)
choices = re.search(r"--sort \{([a-z,]+)\}", HELP["query.py"])
check("SKILL.md's --sort values are query.py's choices",
      bool(m and choices) and set(m.group(1).split("|")) <= set(choices.group(1).split(",")),
      f"{m and m.group(1)} vs {choices and choices.group(1)}: edit {SKILL_REL} or query.py")


# ── a fixture from the committed corpus, and the CLI run on it ───────────────

def transcript_info(vid: str) -> dict | None:
    p = atu.TRANSCRIPTS / f"{vid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def title_key(t: dict) -> str:
    """Titles folded as query.py's collapse_dupes() folds them."""
    return query.norm(t["title"])


def pick_fixture(talks: list[dict]) -> list[dict]:
    """A handful of committed talks that between them produce every output string.

    By property, not id: three English exact-timing transcripts that say
    "agents" (with topics, for the `topics:` line), one estimated-timing
    transcript (for `~m:ss`), a title uploaded twice with a transcript (for
    `(also: …)`) and one talk without a transcript.
    """
    seen = collections.Counter(title_key(t) for t in talks)
    key = title_key
    picked, exact, est, dup, bare = [], 0, 0, None, 0
    for t in talks:
        info = transcript_info(t["id"])
        if dup is None and seen[key(t)] > 1 and info:
            dup = key(t)
            picked += [x for x in talks if key(x) == dup]
            continue
        if not info:
            said = " ".join([t["title"], t["description"], *t["tags"], *t["speakers"]]).lower()
            if bare < 1 and t.get("topics") and "agent" not in said and seen[key(t)] == 1:
                picked.append(t)
                bare += 1
            continue
        text = " ".join(s.get("text", "") for s in info.get("segments", []))
        if (exact < 3 and info.get("timing") == "exact" and info.get("language") == "en"
                and t.get("topics") and " agents " in text and len(text.split()) > 2000):
            picked.append(t)
            exact += 1
        elif est < 1 and info.get("timing") == "estimated" and " agents " in text:
            picked.append(t)
            est += 1
        if exact == 3 and est == 1 and dup and bare:
            break
    check("the committed corpus has every kind of talk the fixture needs",
          exact == 3 and est == 1 and dup is not None and bare == 1,
          f"exact {exact}/3, estimated {est}/1, re-upload {dup is not None}, untranscribed {bare}/1")
    # One talk once, in corpus order (the re-upload group may repeat a pick).
    ids, out = set(), []
    for t in talks:
        if t["id"] in {p["id"] for p in picked} and t["id"] not in ids:
            ids.add(t["id"])
            out.append(t)
    return out


PRELUDE = (
    "import os, pathlib, runpy, sys; sys.path.insert(0, '.'); "
    "os.environ['CONTRACT_STUB'] and sys.path.insert(0, os.environ['CONTRACT_STUB']); import atu; "
    "r = pathlib.Path(sys.argv[1]); atu.DATA = r; atu.TALKS_JSON = r / 'talks.json'; "
    "atu.TRANSCRIPTS = r / 'transcripts'; atu.TALKS_DB = r / 'talks.db'; "
    "atu.SEARCH_META = r / 'search-meta.json'; atu.TINDEX = r / 'tindex'; "
    "atu.TALKS_MD = r / 'talks'; atu.CATALOG = r / 'catalog'; "
    "script = sys.argv[2]; sys.argv = [script] + sys.argv[3:]; "
    "runpy.run_path(script, run_name='__main__')"
)


def run(tmp: pathlib.Path, script: str, *args: str, stub: pathlib.Path | None = None):
    """(rc, stdout, stderr) of a tool run on the fixture; `stub` goes first on sys.path."""
    env = {**os.environ, "NO_COLOR": "1", "PYTHONHASHSEED": "0", "CONTRACT_STUB": str(stub or "")}
    r = subprocess.run([sys.executable, "-c", PRELUDE, str(tmp), script, *args],
                       cwd=TOOLS, env=env, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def says(name: str, text: str, needle: str, where: str) -> None:
    check(f"{name}: {needle!r}", needle in text,
          f"{where} no longer prints {needle!r}, which {SKILL_REL} tells the model to read; "
          f"edit both in one change")


talks = atu.load_talks()
fixture = pick_fixture(talks)
doc = json.loads(atu.TALKS_JSON.read_text(encoding="utf-8"))

with tempfile.TemporaryDirectory() as tmp_s:
    tmp = pathlib.Path(tmp_s)
    (tmp / "transcripts").mkdir()
    atu.write_json(tmp / "talks.json", {**{k: v for k, v in doc.items() if k != "talks"},
                                        "count": len(fixture), "talks": fixture})
    for t in fixture:
        src = atu.TRANSCRIPTS / f"{t['id']}.json"
        if src.exists():
            shutil.copy(src, tmp / "transcripts" / src.name)

    rc, out, err = run(tmp, "build_index.py", "-q")
    check("build_index.py builds the fixture's talks.db", rc == 0 and (tmp / "talks.db").exists(),
          (out + err)[-400:])

    exact = [t for t in fixture if (transcript_info(t["id"]) or {}).get("timing") == "exact"]
    est = next(t for t in fixture if (transcript_info(t["id"]) or {}).get("timing") == "estimated")
    bare = next(t for t in fixture if not transcript_info(t["id"]) and title_key(t) not in
                {title_key(x) for x in fixture if x is not t})
    dup = [t for t in fixture if sum(title_key(x) == title_key(t) for x in fixture) > 1]

    # query.py, text: the hit block the skill describes.
    rc, out, err = run(tmp, "query.py", "agents", "-n", "15", "--no-semantic")
    check("query.py runs on the fixture", rc == 0, err[-400:])
    for needle in ("· transcript", "· match: ", "topics: ", "&t="):
        says("query.py text", out, needle, "query.py's hit block")
    if dup:   # the picker has already failed when there is none
        confs = [a for c in sorted({t["conference"] for t in dup}) for a in ("--conference", c)]
        rc, out2, _ = run(tmp, "query.py", "--no-semantic", "-n", "50", *confs)
        says("query.py re-upload", out2, "(also: ", "query.py's collapse_dupes")
    rc, out2, err2 = run(tmp, "query.py", "agents", "--no-semantic", "--conference",
                         est["conference"])
    says("query.py estimated timing", out2, "~", "fmt_ts() for an estimated transcript")

    # Notes: stderr normally, `_note: …_` in stdout under --excerpt.
    rc, out, err = run(tmp, "query.py", "agents zzqxjvw", "--no-semantic")
    says("query.py relaxation (stderr)", err, "no talk has every word — dropped ", "query.py's relaxation note")
    rc, out, err = run(tmp, "query.py", "llm", "--no-semantic")
    says("query.py expansion (stderr)", err, "expanded ", "query.py's synonym note")
    rc, out, err = run(tmp, "query.py", "agents zzqxjvw", "-n", "1", "--no-semantic", "--excerpt")
    says("query.py --excerpt notes (stdout)", out, "_note: no talk has every word", "query.py --excerpt")
    check("query.py --excerpt keeps the notes off stderr", "no talk has every word" not in err,
          f"{SKILL_REL} says the notes move into the output under --excerpt")

    # --stats tables and the semantic strings (the layer is absent here and in CI).
    rc, out, err = run(tmp, "query.py", "--stats")
    check("query.py --stats runs", rc == 0, err[-400:])
    for needle in ("year", "conference", "topic", "transcript"):
        says("query.py --stats", out.lower(), needle, "query.py --stats")
    # The layer is optional and absent in CI, so a stub stands in for
    # semantic.py: it "finds" the untranscribed fixture talk, which says
    # nothing about agents, so the hit is the vectors' alone.
    stub = tmp / "stub"
    stub.mkdir()
    (stub / "semantic.py").write_text(
        "def why_unavailable(): return None\n"
        "def has_chunks(): return False\n"
        f"def search_talks(text, k, pool=None): return [({bare['id']!r}, 0.5)]\n"
        "def fuse_rrf(a, b):\n"
        "    s = {}\n"
        "    for lst in (a, b):\n"
        "        for r, x in enumerate(lst, 1): s[x] = s.get(x, 0) + 1 / (60 + r)\n"
        "    return sorted(s.items(), key=lambda kv: -kv[1])\n", encoding="utf-8")
    rc, out, err = run(tmp, "query.py", "agents", "-n", "50", "--semantic", stub=stub)
    check("query.py runs with a (stub) semantic layer", rc == 0, err[-400:])
    says("query.py semantic-only hit", out,
         "(semantic match: none of the query's words, near it in meaning)", "query.py's render()")
    check("query.py: stderr `semantic layer on: 1 talks found by meaning alone`",
          bool(re.search(r"semantic layer on: 1 talks? found by meaning alone", err)),
          f"{SKILL_REL}: it says on stderr how many it added that way; got {err[-300:]!r}")
    fsrc = (TOOLS / "fetch_transcripts.py").read_text(encoding="utf-8")
    says("fetch_transcripts.py source", fsrc, "--retry-after will not resume", "fetch_transcripts.py")

    # --json: a bare array with the keys the skill names.
    rc, out, err = run(tmp, "query.py", "agents", "--json", "--no-semantic")
    try:
        data = json.loads(out)
    except ValueError:
        data = None
    check("query.py --json is a bare array of objects",
          isinstance(data, list) and data and all(isinstance(h, dict) for h in data),
          f"{SKILL_REL} and the browser suite parse it as a list; got {type(data).__name__}")
    full_keys = {"id", "title", "speakers", "conference", "year", "url", "youtube_url",
                 "has_transcript", "tags", "channel", "published_at", "moments", "matched",
                 "duration_min", "topics", "snippet"}
    for k in sorted(full_keys):
        check(f"query.py --json carries {k!r}", bool(data) and all(k in h for h in data),
              f"{SKILL_REL} names this field of --json")
    if data:
        m0 = next((h["moments"] for h in data if h.get("moments")), [])
        check("query.py --json moments are {start, text}",
              bool(m0) and all(set(x) == {"start", "text"} for x in m0), str(m0[:1]))
    rc, out, err = run(tmp, "query.py", "agents", "--json", "--brief", "--no-semantic")
    try:
        brief = json.loads(out)
    except ValueError:
        brief = None
    check("query.py --json --brief is a bare array", isinstance(brief, list) and bool(brief))
    brief_keys = {"title", "speakers", "conference", "year", "duration_min", "has_transcript",
                  "matched", "topics", "snippet", "url"}
    for k in sorted(brief_keys):
        check(f"query.py --json --brief carries {k!r}", bool(brief) and all(k in h for h in brief),
              f"{SKILL_REL} lists it among --brief's fields")
    check("query.py --brief leaves out the tags and channel",
          bool(brief) and not any("tags" in h or "channel" in h for h in brief),
          f"{SKILL_REL} says --brief is about a fifth of --json's bytes")
    rc, out, err = run(tmp, "query.py", "agents", "--ids", "--no-semantic")
    lines = out.splitlines()
    check("query.py --ids prints one fixture id a line",
          bool(lines) and all(ln in {t["id"] for t in fixture} for ln in lines), out[:200])

    # excerpt.py: the passages, the notes, the coverage line, the views.
    ids = [t["id"] for t in exact[:2]]
    rc, out, err = run(tmp, "excerpt.py", *ids, "-q", "agents")
    check("excerpt.py runs on the fixture", rc == 0, err[-400:])
    says("excerpt.py", out, "&t=", "excerpt.py's deep links")
    check("excerpt.py: `[m:ss](url&t=Ns)` links", bool(re.search(r"\[\d+:\d\d\]\([^)]*&t=\d+s\)", out)),
          f"{SKILL_REL} describes passages deep-linked to the second")
    check("excerpt.py: the closing `N of M words` line", bool(re.search(r"\d[\d,]* of [\d,]+ words", out)),
          f"{SKILL_REL}: it closes with how much of the transcript you have seen")
    rc, out, _ = run(tmp, "excerpt.py", ids[0], "-q", "zzqxjvw")
    says("excerpt.py, nothing matched", out, "_note: ", "excerpt.py's print_notes()")
    says("excerpt.py, nothing matched", out, "showing the opening", "excerpt.py")
    rc, out, _ = run(tmp, "excerpt.py", ids[0], "-q", "agents", "--quotes")
    says("excerpt.py --quotes", out, "matching passages quoted", "excerpt.py --quotes")
    rc, out, _ = run(tmp, "excerpt.py", ids[0], "-q", "agents", "--outline")
    check("excerpt.py --outline: 2-minute buckets with a # column",
          "#" in out and bool(re.search(r"\b2:00\b|\b4:00\b", out)), out[:300])
    rc, out, _ = run(tmp, "excerpt.py", est["id"], "-q", "agents")
    check("excerpt.py: `~m:ss` on an estimated transcript", bool(re.search(r"~\d+:\d\d", out)),
          f"{SKILL_REL}: a timestamp printed as ~12:34 is interpolated")
    rc, out, _ = run(tmp, "excerpt.py", "--at", "5:00", "-n", "1", ids[0])
    at = [int(x) for x in re.findall(r"&t=(\d+)s", out)]
    check("excerpt.py --at m:ss reads a window there", rc == 0 and any(240 <= x <= 300 for x in at),
          f"deep links at {at}")
    md = f"talks/{exact[0]['conference']}/{exact[0]['id']}-{exact[0]['slug']}.md"
    rc, out, err = run(tmp, "excerpt.py", md, "-q", "agents", "-n", "1")
    check("excerpt.py takes a talks/<conf>/<id>-<slug>.md path", rc == 0 and "&t=" in out,
          f"{md}: {err[-200:]}")
    rc, out, err = run(tmp, "excerpt.py", exact[0]["url"], "-q", "agents", "-n", "1")
    check("excerpt.py takes a YouTube URL", rc == 0 and "&t=" in out, err[-200:])
    item_keys = {"passages": {"start", "end", "text", "words"},
                 "quotes": {"start", "text", "words"},
                 "outline": {"start", "end", "words", "hits", "terms"}}
    for view, mode, payload in (((), "passages", "passages"), (("--quotes",), "quotes", "quotes"),
                                (("--outline",), "outline", "outline")):
        rc, out, err = run(tmp, "excerpt.py", "-q", "agents", "--json", *view, *ids)
        try:
            ex = json.loads(out)
        except ValueError:
            ex = None
        ok = (isinstance(ex, list) and sorted(x.get("id") for x in ex if isinstance(x, dict)) == sorted(ids)
              and all(x.get("mode") == mode and x.get(payload) and "notes" in x
                      and all(isinstance(i, dict) and item_keys[payload] <= set(i)
                              and all(i[k] not in (None, "") for k in item_keys[payload])
                              for i in x[payload]) for x in ex))
        check(f"excerpt.py --json {' '.join(view) or '(passages)'}: one object a talk, "
              f"its id, mode {mode!r} and a non-empty {payload!r}", ok,
              f"{SKILL_REL} sends the model to --json for these; got {out[:200]!r}")


# ── index.html ↔ search-meta.json ↔ tindex/ ↔ talks.json ─────────────────────

html = INDEX_HTML.read_text(encoding="utf-8")
meta = json.loads(atu.SEARCH_META.read_text(encoding="utf-8"))
mtalks = meta["talks"]
meta_keys = set().union(*(t.keys() for t in mtalks))
# A talk is `t` or `talk` throughout index.html; its keys are one or two letters.
read_keys = set(re.findall(r"\b(?:t|talk)\.([a-z]{1,2})\b", html))
check("index.html reads per-talk keys at all", len(read_keys) >= 10, str(sorted(read_keys)))
for k in sorted(read_keys - meta_keys):
    check(f"index.html reads talk key {k!r} and search-meta.json has it", False,
          "build_index.py build_browser_index() no longer writes it; the page would read undefined")
for k in sorted(meta_keys - read_keys):
    check(f"search-meta.json key {k!r} is read by index.html", False,
          "a key no page reads is bytes every visitor downloads (the 6 MiB trigger)")
check("every search-meta.json key is read by index.html, and only those", read_keys == meta_keys,
      f"page reads {sorted(read_keys)}, file has {sorted(meta_keys)}")
check("search-meta.json has the `topics` list index.html maps `k` through",
      isinstance(meta.get("topics"), list) and all(
          0 <= i < len(meta["topics"]) for t in mtalks for i in t.get("k", [])))

ALWAYS = ("i", "v", "t", "d", "s", "c", "cs", "g", "e", "y", "m", "a", "p", "u", "w")
for k in ALWAYS:
    lacking = [t.get("v") for t in mtalks if k not in t]
    check(f"every search-meta.json record has {k!r}", not lacking,
          f"{len(lacking)} lack it, e.g. {lacking[:3]}: index.html reads it on every talk")
bad_k = [t["id"] for mt, t in zip(mtalks, talks)
         if [meta["topics"][i] for i in mt.get("k", [])] != (t.get("topics") or [])]
check("search-meta.json's `k` is talks.json's topics, omitted when none", not bad_k, str(bad_k[:5]))
bad_x = [t["v"] for t in mtalks if ("x" in t and (t["x"] != 1 or not t["w"] > 0))
         or ("lg" in t and (not t["w"] > 0 or not isinstance(t["lg"], str) or t["lg"] == "en"))]


def timing_of(vid: str) -> str | None:
    """The transcript's `timing`, read from its first bytes (the header precedes the segments)."""
    p = atu.TRANSCRIPTS / f"{vid}.json"
    with p.open(encoding="utf-8") as f:
        m = re.search(r'"timing"\s*:\s*"(\w+)"', f.read(4096))
    return m.group(1) if m else json.loads(p.read_text(encoding="utf-8")).get("timing")


bad_est = [t["v"] for t in mtalks if t.get("w", 0) > 0
           and ("x" in t) != (timing_of(t["v"]) == "estimated")]
check("search-meta.json carries `x` exactly on the indexed transcripts whose timing is estimated",
      not bad_est, f"{bad_est[:5]}: index.html would show interpolated times as measured, or the reverse")
check("`x` and `lg` appear only on talks with an indexed transcript, as 1 and a non-English code",
      not bad_x, str(bad_x[:5]))
check("search-meta.json has one record per talks.json talk", len(mtalks) == len(talks),
      f"{len(mtalks)} vs {len(talks)}")
pairs = (("v", "video_id"), ("t", "title"), ("cs", "conference"), ("c", "conference_name"),
         ("y", "year"), ("m", "duration_min"), ("s", "speakers"), ("g", "category"),
         ("e", "edition"), ("a", "tags"), ("p", "published_at"), ("u", "conference_site"))
names = ", ".join(k for k, _ in pairs)
bad = [(n, k) for n, (mt, t) in enumerate(zip(mtalks, talks), 1)
       for k, src in pairs if mt.get("i") != n or mt.get(k) != t.get(src)]
check(f"search-meta.json's i, {names} are talks.json's, in its order", not bad,
      f"first differences (i, key): {bad[:5]}: index.html shows and filters on these fields")
bad_d = [t["id"] for mt, t in zip(mtalks, talks)
         if mt.get("d") != build_index.clip(t.get("description"), build_index.META_DESC_CHARS)]
check("search-meta.json's `d` is talks.json's description clipped to META_DESC_CHARS", not bad_d,
      f"{bad_d[:5]}: the page's description line and search would drift from the catalogue")
bad_l = [t["id"] for mt, t in zip(mtalks, talks)
         if mt.get("l") != (t["url"] if not t.get("youtube_url") and t.get("url") else None)]
check("search-meta.json carries `l` = talks.json's url exactly for the talks without a YouTube URL",
      not bad_l, str(bad_l[:5]))

manifest = json.loads((atu.TINDEX / "_manifest.json").read_text(encoding="utf-8"))
man_read = set(re.findall(r"\bMANIFEST\.([a-z_]+)", html))
for inner in re.findall(r"\{([^{}]*)\}\s*=\s*MANIFEST\b", html):
    man_read |= {part.split(":")[0].strip() for part in inner.split(",") if part.strip()}
check("index.html's manifest reads were found", {"shards", "doc_len", "avg_doc_len"} <= man_read,
      str(sorted(man_read)))
for k in sorted(man_read):
    check(f"tindex/_manifest.json has {k!r}, which index.html reads", k in manifest,
          "build_index.py no longer writes it into the manifest")
check("the manifest's avg_doc_len is a positive number and n_docs counts doc_len",
      isinstance(manifest.get("avg_doc_len"), (int, float)) and manifest["avg_doc_len"] > 0
      and manifest.get("n_docs") == len(manifest.get("doc_len", {})),
      f"avg_doc_len {manifest.get('avg_doc_len')!r}, n_docs {manifest.get('n_docs')!r}: "
      "index.html divides by avg_doc_len")
files = {p.stem for p in atu.TINDEX.glob("*.json")} - {"_manifest"}
check("tindex/_manifest.json lists exactly the shard files", set(manifest["shards"]) == files,
      f"listed only: {sorted(set(manifest['shards']) - files)[:5]}, "
      f"on disk only: {sorted(files - set(manifest['shards']))[:5]}")
with_w = {str(t["i"]) for t in mtalks if t.get("w", 0) > 0}
check("the manifest's doc_len covers exactly the talks whose `w` > 0",
      set(manifest["doc_len"]) == with_w,
      f"doc_len only: {sorted(set(manifest['doc_len']) - with_w)[:5]}, "
      f"w only: {sorted(with_w - set(manifest['doc_len']))[:5]}")
missing_tr = [t["v"] for t in mtalks if t.get("w", 0) > 0
              and not (atu.TRANSCRIPTS / f"{t['v']}.json").exists()]
check("every talk with `w` > 0 has data/transcripts/<v>.json, which index.html fetches",
      not missing_tr, str(missing_tr[:5]))

def entry_problem(e: dict) -> str | None:
    """What is wrong with one shard entry's shape, as index.html reads it."""
    num = (int, float)
    if not (e.get("p") or e.get("d")):
        return "neither transcript postings `p` nor description postings `d`"
    if "p" in e:
        if not isinstance(e.get("f"), num):
            return "transcript postings `p` without a numeric idf `f` (the score becomes NaN)"
        if not all(isinstance(r, list) and len(r) == 3 and isinstance(r[0], int)
                   and isinstance(r[1], int) and isinstance(r[2], str) for r in e["p"]):
            return "a `p` row that is not [talk i, tf, positions]"
    if "d" in e and not all(isinstance(r, list) and len(r) == 2 and all(isinstance(x, int) for x in r)
                            for r in e["d"]):
        return "a `d` row that is not [talk i, tf]"
    if "m" in e and not isinstance(e["m"], int):
        return "a non-integer `m`"
    return None


entry_keys, bad_ids, bad_shape, n_max = set(), [], [], len(mtalks)
for p in sorted(atu.TINDEX.glob("*.json")):
    if p.name == "_manifest.json":
        continue
    for term, e in json.loads(p.read_text(encoding="utf-8")).items():
        entry_keys |= set(e)
        why = entry_problem(e)
        if why:
            bad_shape.append((p.stem, term, why))
            continue
        for row in e.get("p", []) + e.get("d", []):
            if not 1 <= row[0] <= n_max:
                bad_ids.append((p.stem, term, row[0]))
check("every shard entry has the shape index.html scores", not bad_shape, str(bad_shape[:3]))
check("every shard posting names a search-meta.json talk `i`", not bad_ids, str(bad_ids[:5]))
for k in sorted(entry_keys):
    check(f"shard entry key {k!r} is read by index.html",
          bool(re.search(rf"\be\.{k}\b", html)),
          "build_index.py writes it; index.html's entryOf() callers never read it")


# ── assemble_site.sh copies what exists, and what the page fetches ──────────

sh = ASSEMBLE.read_text(encoding="utf-8")
copied, published = [], []   # sources under the repo; where each lands under $out
for line in sh.splitlines():
    if not re.match(r"\s*cp\b", line):
        continue
    words = [w for w in shlex.split(line, comments=True)[1:] if not w.startswith("-")]
    srcs, dest = [w.replace("$root/", "") for w in words[:-1]], words[-1]
    check(f"assemble_site.sh copies into $out: {line.strip()}", dest.startswith("$out"), dest)
    dest = dest.replace("$out", "").strip("/") if dest.startswith("$out") else dest
    into_dir = words[-1].endswith("/") or len(srcs) > 1
    copied += srcs
    published += [(f"{dest}/{pathlib.PurePath(s).name}" if into_dir else dest).strip("/")
                  for s in srcs]
check("assemble_site.sh copies something", len(copied) >= 5, str(copied))
for rel in copied:
    check(f"assemble_site.sh copies {rel}, which exists", (ROOT / rel).exists(),
          "a missing source makes the deploy fail under set -e")
fetched = set(re.findall(r"fetch\(\s*[`'\"]([^`'\"$]+)", html))
for path in sorted(fetched):
    covered = any(path == c or path.startswith(c + "/") for c in published)
    check(f"index.html fetches {path} and assemble_site.sh copies it", covered,
          "the published site would 404 where the local checkout works")

# The parse above cannot see an mkdir that changes where `cp -r` lands, so the
# script also runs, on a skeleton: every source it copies, as empty files (a
# directory gets two of its real names and _misses.json), and the result is read.
with tempfile.TemporaryDirectory() as skel_s:
    skel = pathlib.Path(skel_s)
    (skel / "tools").mkdir()
    shutil.copy(ASSEMBLE, skel / "tools" / ASSEMBLE.name)
    for rel in copied:
        src, dst = ROOT / rel, skel / rel
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
            names = sorted(x.name for x in src.iterdir())
            keep = set(names[:2]) | ({"_manifest.json"} & set(names)) | {"_misses.json"}
            for name in keep:
                (dst / name).write_text("{}", encoding="utf-8")
        elif src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text("", encoding="utf-8")
    r = subprocess.run(["bash", str(skel / "tools" / ASSEMBLE.name), str(skel / "site")],
                       capture_output=True, text=True)
    check("assemble_site.sh runs on a skeleton of the repository", r.returncode == 0,
          (r.stdout + r.stderr)[-300:])
    site = skel / "site"
    for path in sorted(fetched):
        target = site / path
        ok = (target.is_dir() and any(x.suffix == ".json" for x in target.iterdir())) \
            if path.endswith("/") else target.is_file()
        check(f"the assembled site has {path}" + (" with files in it" if path.endswith("/") else ""),
              ok, "where index.html fetches it; the published site would 404 there")
    tr_site = site / "data" / "transcripts"
    check("the assembled site leaves out _misses.json", not (tr_site / "_misses.json").exists(),
          "fetcher bookkeeping is not content")
check("index.html's fetch paths were found", len(fetched) >= 3, str(sorted(fetched)))


# ── and nothing above wrote to the repository ───────────────────────────────

check("the tree and data/talks.db are as they were", git_state() == STATE_BEFORE,
      "a check wrote into the repository; it must be read-only")

if FAILS:
    print(f"\n{len(FAILS)} contract check(s) failed")
    sys.exit(1)
print("\nall contract checks passed")
