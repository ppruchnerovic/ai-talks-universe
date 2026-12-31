#!/usr/bin/env python3
"""Offline checks for the coverage table in refresh_report.py — no network, no
git, no data/ directory: a small corpus built in memory.

What is worth testing here is that the table can be trusted as a work list.

The reason split is the first thing: `members-only` means "stop spending
credits on this video", so a talk that lands there by mistake is never retried
and nothing flags it. A 403 alone is not enough, and neither is a detail that
says "age-restricted or members-only" — the split is allowed to under-count
members-only and is not allowed to guess.

The year filter is the second: the table is the 2026 gap, and one 2025 or
undated talk leaking in moves a conference up the list for work nobody needs.

Order and determinism are the third: the report is committed and diffed, so
the same corpus has to render to the same bytes whatever order the talks, the
misses or a set happen to arrive in.

    cd tools && python3 test_refresh_report.py
"""

import sys

sys.path.insert(0, ".")
import refresh_report as R

FAILS = []


def check(label, cond, detail=None):
    print(f"{'ok  ' if cond else 'FAIL'} {label}")
    if not cond:
        FAILS.append(label)
        if detail is not None:
            print(f"       {detail!r}")


def finish():
    print("\n" + (f"{len(FAILS)} FAILED: {FAILS}" if FAILS else "all checks passed"))
    sys.exit(1 if FAILS else 0)


# ── the existing report is left alone ───────────────────────────────────────
OLD = [{"video_id": "v1", "conference": "alpha", "title": "One", "channel": "c",
        "description": "d", "year": 2026, "speakers": ["A"], "tags": ["t"],
        "published_at": "2026-01-01", "topics": ["x"]}]
res = R.report(OLD, OLD, 0.02)
check("report still returns (markdown, False) for an unchanged corpus",
      isinstance(res, tuple) and len(res) == 2 and isinstance(res[0], str)
      and res[1] is False, res)

# ── the new functions exist ─────────────────────────────────────────────────
gap_reason = getattr(R, "gap_reason", None)
coverage_rows = getattr(R, "coverage_rows", None)
coverage = getattr(R, "coverage", None)
check("refresh_report has gap_reason", callable(gap_reason))
check("refresh_report has coverage_rows", callable(coverage_rows))
check("refresh_report has coverage", callable(coverage))
if not (callable(gap_reason) and callable(coverage_rows) and callable(coverage)):
    finish()

# ── gap_reason: detail strings as they stand in _misses.json today ──────────
MEMBERS = ('supadata: HTTP 403 {"error":"forbidden","message":"Forbidden",'
           '"details":"This video requires channel membership to access.",'
           '"documentationUrl":"https://docs.supadata.ai/errors/forbidden"}')
NO_TIMED = "supadata: no timed transcript for this video"
NO_SUBS = "yt-dlp: [info] There are no subtitles for the requested languages"
AGE = ('supadata: HTTP 403 {"error":"forbidden","message":"Forbidden",'
       '"details":"This video is age-restricted and requires authentication",'
       '"documentationUrl":"https://docs.supadata.ai/errors/forbidden"}')
EITHER = ('supadata: HTTP 403 {"error":"forbidden","message":"Forbidden",'
          '"details":"Video is restricted (age-restricted or members-only)",'
          '"documentationUrl":"https://docs.supadata.ai/errors/forbidden"}')


def miss(detail, conference="goto"):
    return {"conference": conference, "reason": "LookupError", "detail": detail}


check("a video with no miss entry is pending", gap_reason(None) == "pending",
      gap_reason(None))
check("a 403 that says the video requires channel membership is members-only",
      gap_reason(miss(MEMBERS)) == "members-only", gap_reason(miss(MEMBERS)))
check("no timed transcript is a plain miss",
      gap_reason(miss(NO_TIMED)) == "miss", gap_reason(miss(NO_TIMED)))
check("no subtitles from yt-dlp is a plain miss",
      gap_reason(miss(NO_SUBS)) == "miss", gap_reason(miss(NO_SUBS)))
check("an age-restricted 403 is a miss: a 403 alone is not members-only",
      gap_reason(miss(AGE)) == "miss", gap_reason(miss(AGE)))
check("'age-restricted or members-only' is a miss: it does not say which",
      gap_reason(miss(EITHER)) == "miss", gap_reason(miss(EITHER)))

# ── the corpus ──────────────────────────────────────────────────────────────


def talk(vid, conference, year, speakers):
    return {"id": vid, "video_id": vid, "conference": conference, "year": year,
            "speakers": speakers, "title": f"Talk {vid}"}


S = ["Ada Lovelace"]

# Listed in an order that is neither the expected one nor alphabetical, so a
# function that merely keeps first-seen order fails.
TALKS = [
    # echo and delta tie on both gaps: only the slug can order them
    talk("e1", "echo", 2026, S),
    talk("e2", "echo", 2026, S),
    talk("d1", "delta", 2026, S),
    talk("d2", "delta", 2026, S),
    # goto: one speaker gap, five transcript gaps of every kind
    talk("g1", "goto", 2026, S),
    talk("g2", "goto", 2026, S),
    talk("g3", "goto", 2026, S),
    talk("g4", "goto", 2026, S),
    talk("g5", "goto", 2026, []),
    # alpha and bravo tie on the speaker gap: bravo has more transcript gaps
    talk("a1", "alpha", 2026, []),
    talk("a2", "alpha", 2026, []),
    talk("a3", "alpha", 2026, S),
    talk("b1", "bravo", 2026, []),
    talk("b2", "bravo", 2026, []),
    talk("b3", "bravo", 2026, S),
    # charlie: the largest speaker gap and every transcript in hand
    talk("c1", "charlie", 2026, []),
    talk("c2", "charlie", 2026, []),
    talk("c3", "charlie", 2026, []),
    talk("c4", "charlie", 2026, S),
]
# c2 has no `speakers` key at all, which counts the same as an empty list
del TALKS[16]["speakers"]
assert TALKS[16]["id"] == "c2"

HAVE = {"a2", "a3", "b3", "c1", "c2", "c3", "c4"}

MISSES = {
    "g1": miss(MEMBERS),
    "g2": miss(NO_TIMED),
    "g3": miss(AGE),
    "g4": miss(EITHER),
    "d1": miss(MEMBERS, "delta"),
    "d2": miss(NO_TIMED, "delta"),
    "b1": miss(NO_SUBS, "bravo"),
    # stale: c1 has a transcript now, the entry was never cleaned up
    "c1": miss(MEMBERS, "charlie"),
    # ids that are in no talk record
    "zz1": miss(MEMBERS, "goto"),
    "zz2": miss(NO_TIMED, "ghost"),
}

KEYS = ("conference", "talks", "no_speakers", "no_transcript", "miss",
        "members_only", "pending")
COUNTS = KEYS[1:]

EXPECTED = [
    ("charlie", 4, 3, 0, 0, 0, 0),
    ("bravo", 3, 2, 2, 1, 0, 1),
    ("alpha", 3, 2, 1, 0, 0, 1),
    ("goto", 5, 1, 5, 3, 1, 1),
    ("delta", 2, 0, 2, 1, 1, 0),
    ("echo", 2, 0, 2, 0, 0, 2),
]
TOTAL = tuple(sum(r[i] for r in EXPECTED) for i in range(1, 7))


def flat(rows):
    return [tuple(r.get(k) for k in KEYS) for r in rows]


def by_conf(rows):
    return {r["conference"]: r for r in rows}


# ── coverage_rows ───────────────────────────────────────────────────────────
rows = coverage_rows(TALKS, MISSES, HAVE)
check("coverage_rows returns a list of dicts",
      isinstance(rows, list) and all(isinstance(r, dict) for r in rows), rows)
check("each row has exactly the seven contract keys",
      bool(rows) and all(set(r) == set(KEYS) for r in rows),
      [sorted(r) for r in rows])
check("one row per conference, and no totals row in the list",
      sorted(r["conference"] for r in rows)
      == ["alpha", "bravo", "charlie", "delta", "echo", "goto"],
      [r["conference"] for r in rows])
check("the largest speaker gap comes first",
      rows and rows[0]["conference"] == "charlie",
      [r["conference"] for r in rows])
check("a tie on the speaker gap is broken by the larger transcript gap",
      [r["conference"] for r in rows if r["conference"] in ("alpha", "bravo")]
      == ["bravo", "alpha"], [r["conference"] for r in rows])
check("a tie on both gaps is broken by the slug, ascending",
      [r["conference"] for r in rows if r["conference"] in ("delta", "echo")]
      == ["delta", "echo"], [r["conference"] for r in rows])
check("the whole order is speaker gap, transcript gap, slug",
      [r["conference"] for r in rows] == [e[0] for e in EXPECTED],
      [r["conference"] for r in rows])
check("every count in every row is as expected", flat(rows) == EXPECTED,
      flat(rows))
check("miss + members_only + pending equals no_transcript in every row",
      all(r["miss"] + r["members_only"] + r["pending"] == r["no_transcript"]
          for r in rows), flat(rows))
check("a missing speakers key counts as no speakers, like an empty list",
      by_conf(rows)["charlie"]["no_speakers"] == 3, by_conf(rows)["charlie"])
check("goto splits into three misses, one members-only and one pending",
      tuple(by_conf(rows)["goto"][k] for k in ("miss", "members_only", "pending"))
      == (3, 1, 1), by_conf(rows)["goto"])
check("a talk with a transcript is not a gap even with a stale miss entry",
      tuple(by_conf(rows)["charlie"][k] for k in COUNTS[2:]) == (0, 0, 0, 0),
      by_conf(rows)["charlie"])
check("miss entries for ids that are in no talk are ignored",
      "ghost" not in by_conf(rows)
      and flat(coverage_rows(TALKS, {k: v for k, v in MISSES.items()
                                     if not k.startswith("zz")}, HAVE))
      == flat(rows))
check("a transcript id that is in no talk is ignored",
      flat(coverage_rows(TALKS, MISSES, HAVE | {"nobody", "zz1"})) == flat(rows))

# order independence
MISSES_REV = dict(reversed(list(MISSES.items())))
check("reversing the talks does not change the rows",
      flat(coverage_rows(TALKS[::-1], MISSES, HAVE)) == flat(rows),
      flat(coverage_rows(TALKS[::-1], MISSES, HAVE)))
check("the insertion order of the misses does not change the rows",
      flat(coverage_rows(TALKS, MISSES_REV, HAVE)) == flat(rows))
check("a frozenset built in another order gives the same rows",
      flat(coverage_rows(TALKS, MISSES, frozenset(sorted(HAVE, reverse=True))))
      == flat(rows))
check("the inputs are not modified",
      [t["id"] for t in TALKS][:3] == ["e1", "e2", "d1"] and len(TALKS) == 19
      and len(MISSES) == 10 and len(HAVE) == 7 and "speakers" not in TALKS[16])

# ── the year filter ─────────────────────────────────────────────────────────
OTHER = [
    talk("o1", "alpha", 2025, []),       # would lift alpha above bravo
    talk("o2", "alpha", 2025, []),
    talk("o3", "oldconf", 2025, []),     # a conference with nothing in 2026
    talk("o4", "oldconf", 2025, S),
    talk("n1", "echo", None, []),        # undated, with both gaps
    talk("n2", "undated", None, []),
]
OTHER_MISSES = {"o1": miss(MEMBERS, "alpha"), "o3": miss(NO_TIMED, "oldconf"),
                "n1": miss(MEMBERS, "echo")}
MIXED = OTHER[:3] + TALKS + OTHER[3:]
MIXED_MISSES = {**OTHER_MISSES, **MISSES}

mixed_rows = coverage_rows(MIXED, MIXED_MISSES, HAVE | {"o4"})
check("2025 and undated talks with gaps change nothing in the 2026 rows",
      flat(mixed_rows) == EXPECTED, flat(mixed_rows))
check("a conference with no 2026 talk gets no row",
      not {"oldconf", "undated"} & set(by_conf(mixed_rows)),
      [r["conference"] for r in mixed_rows])
check("year defaults to 2026",
      flat(coverage_rows(MIXED, MIXED_MISSES, HAVE | {"o4"}, year=2026))
      == flat(mixed_rows))
rows25 = coverage_rows(MIXED, MIXED_MISSES, HAVE | {"o4"}, year=2025)
check("year=2025 selects the other set, sorted the same way",
      flat(rows25) == [("alpha", 2, 2, 2, 0, 1, 1), ("oldconf", 2, 1, 1, 1, 0, 0)],
      flat(rows25))
check("a year with no talks gives no rows",
      coverage_rows(MIXED, MIXED_MISSES, HAVE, year=2019) == [])

# ── coverage: the markdown ──────────────────────────────────────────────────
HEADER = ("| Conference | Talks | No speakers | No transcript | miss "
          "| members-only | pending |")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def table(md):
    """(header line, separator line, body lines, total line) of the table."""
    lines = [ln for ln in md.splitlines() if ln.startswith("|")]
    return (lines[0] if lines else None, lines[1] if len(lines) > 1 else None,
            lines[2:-1], lines[-1] if len(lines) > 2 else None)


def nums(line):
    return tuple(int(c.replace(",", "")) for c in cells(line)[1:])


md = coverage(TALKS, MISSES, HAVE)
check("coverage returns a string ending with a newline",
      isinstance(md, str) and md.endswith("\n"), md)
if not isinstance(md, str):
    finish()
head, sep, body, total = table(md)
check("the heading names the year",
      "### 2026 coverage by conference" in md.splitlines(), md.splitlines()[:2])
check("the header line is exactly the contract's", head == HEADER, head)
check("the heading comes before the table",
      HEADER in md and md.find("### 2026 coverage by conference") < md.find(HEADER)
      and md.find("### 2026 coverage by conference") >= 0)
check("a separator line with seven columns follows the header",
      sep is not None and len(cells(sep)) == 7
      and all(c and set(c) <= set("-:") for c in cells(sep)), sep)
check("one table line per conference, in coverage_rows order",
      [cells(ln)[0] for ln in body] == [f"`{e[0]}`" for e in EXPECTED],
      [cells(ln)[0] for ln in body])
check("each conference line starts with the slug in backticks",
      bool(body) and all(ln.startswith(f"| `{e[0]}` |")
                         for ln, e in zip(body, EXPECTED)), body)
check("each conference line carries the six numbers in the header's order",
      [nums(ln) for ln in body] == [e[1:] for e in EXPECTED],
      [cells(ln) for ln in body])
check("the last table line is the totals row",
      total is not None and total.startswith("| **Total** |"), total)
check("the totals are the column sums",
      total is not None and len(cells(total)) == 7 and nums(total) == TOTAL
      and TOTAL == (19, 8, 12, 5, 2, 5), total)
check("nothing follows the totals row but the newline",
      total is not None and md.rstrip("\n").endswith(total), md[-80:])

check("the same input gives the identical string",
      coverage(TALKS, MISSES, HAVE) == md)
check("reversed talks and reordered misses give the identical string",
      coverage(TALKS[::-1], MISSES_REV, frozenset(sorted(HAVE, reverse=True)))
      == md, coverage(TALKS[::-1], MISSES_REV, HAVE))
check("2025 and undated talks leave the 2026 markdown byte-identical",
      coverage(MIXED, MIXED_MISSES, HAVE | {"o4"}) == md)

md25 = coverage(MIXED, MIXED_MISSES, HAVE | {"o4"}, year=2025)
_, _, body25, total25 = table(md25)
check("year=2025 changes the heading and the rows",
      "### 2025 coverage by conference" in md25.splitlines()
      and "2026" not in md25
      and [cells(ln)[0] for ln in body25] == ["`alpha`", "`oldconf`"]
      and total25 is not None and nums(total25) == (4, 3, 3, 1, 1, 1), md25)

# an empty year
empty = coverage([], {}, set())
e_head, e_sep, e_body, e_total = table(empty)
check("an empty corpus still gives the heading, the header and a zero total",
      "### 2026 coverage by conference" in empty.splitlines()
      and e_head == HEADER and e_body == [] and e_total is not None
      and e_total.startswith("| **Total** |") and nums(e_total) == (0,) * 6
      and empty.endswith("\n"), empty)
check("a corpus with no talk in the year renders like an empty one",
      coverage(OTHER, OTHER_MISSES, set()) == empty,
      coverage(OTHER, OTHER_MISSES, set()))

# thousands separators
BIG = [talk(f"big{i:04d}", "bigconf", 2026, [] if i % 2 else S)
       for i in range(1200)]
BIG += [talk("s1", "small", 2026, S)]
big = coverage(BIG, {"big0000": miss(MEMBERS, "bigconf")}, {"s1"})
_, _, big_body, big_total = table(big)
check("a count of 1,000 or more is written with a thousands separator",
      bool(big_body) and cells(big_body[0])
      == ["`bigconf`", "1,200", "600", "1,200", "0", "1", "1,199"],
      big_body[:1])
check("the totals row uses the separator too",
      big_total is not None and cells(big_total)
      == ["**Total**", "1,201", "600", "1,200", "0", "1", "1,199"], big_total)

# ── editions that may be missing ────────────────────────────────────────────
def conf(slug, *types):
    return {"slug": slug, "sources": [{"type": ty} for ty in types]}


def up(conference, edition, *dates):
    return [{"conference": conference, "edition": edition, "published_at": d}
            for d in dates]


REG = [conf("old", "playlist", "playlist"), conf("seeded", "playlist", "videos"),
       conf("chan", "channel"), conf("both", "playlist", "channel"),
       conf("infoq", "infoq"), conf("fresh", "playlist"), conf("late", "playlist"),
       conf("twice", "playlist", "playlist"), conf("edge", "playlist"),
       conf("undated", "playlist"), conf("empty", "playlist")]
STALE_TALKS = [
    *up("fresh", "F 2026", "2026-12-30T10:00:00Z", "2026-12-31"),  # sets "today"
    *up("old", "O 2024", "2024-11-01"), *up("old", "O 2025", "2025-11-20"),
    *up("seeded", "S 2025", "2025-10-01"),
    *up("chan", "C", "2020-01-01"), *up("both", "B", "2020-01-01"),
    *up("infoq", "I", "2020-01-01"),
    *up("late", "L 2025", "2025-06-01", "2025-06-02", "2026-12-01"),
    *up("twice", "Fall 2026", "2026-11-01"), *up("twice", "Spring 2025", "2025-04-01"),
    *up("edge", "E 2025", "2025-12-21"),                           # exactly 375 days
    {"conference": "undated", "edition": "U", "published_at": None},
]
rows = R.stale_editions(REG, STALE_TALKS)
check("stale: only playlist-only conferences with an old newest edition, oldest first",
      [(r["conference"], r["edition"]) for r in rows]
      == [("late", "L 2025"), ("seeded", "S 2025"), ("old", "O 2025")], rows)
check("stale: the age counts from the newest upload in the corpus",
      rows[-1]["days"] == 406 and rows[-1]["date"] == "2025-11-20", rows)
check("stale: one late upload does not make an edition new",
      rows[0]["date"] == "2025-06-02", rows)
check("stale: a day past the limit is listed",
      "edge" in [r["conference"] for r in R.stale_editions(
          REG, [*STALE_TALKS, *up("fresh", "F 2026", "2027-01-01")])])
check("stale: a new year alone flags nothing",
      R.stale_editions([conf("dec", "playlist")],
                       [*up("dec", "D 2026", "2026-12-05"), *up("x", "X", "2027-01-02")]) == [])
check("stale: one rolling playlist holds many editions, told apart by year",
      R.stale_editions([conf("roll", "playlist")],
                       [{**t, "year": int(t["published_at"][:4])} for t in
                        up("roll", "R", "2024-06-01", "2024-06-02", "2024-06-03", "2026-11-01")]
                       + up("x", "X", "2026-12-31")) == [])
check("stale: order of the talks does not matter",
      R.stale(REG, STALE_TALKS[::-1]) == R.stale(REG, STALE_TALKS))
check("stale: nothing to say, nothing printed",
      R.stale([conf("fresh", "playlist")], STALE_TALKS) == "" and R.stale(REG, []) == "")

finish()
