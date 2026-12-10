#!/usr/bin/env python3
"""Offline checks for agenda.py, the agenda-to-recording matcher — no network.

A session's speakers go into a seed and from there into the field weighted 4×
in both rankers, so a wrong match is the worst kind of silent. The rule under
test is "never guess": exact normalised title, date and speaker only to break
ties, a near miss or an ambiguous pair stays unmatched, 2026 talks only. The
last section proves the seed override through the real sync_catalog functions.

    cd tools && python3 test_agenda.py
"""

import copy
import datetime
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, ".")
import agenda as A
import sync_catalog as S

FAILS = []
FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "agenda" / "the-ai-conference-2026.html"


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  {extra}" if extra and not cond else ""))
    if not cond:
        FAILS.append(name)


def ses(title, speakers=("Jane Doe",), date="2026-09-30"):
    return {"title": title, "speakers": list(speakers), "date": date}


def talk(vid, title, year=2026, pub="2026-10-07T12:00:00Z"):
    return {"id": vid, "title": title, "year": year, "published_at": pub, "speakers": []}


def ids(result):
    return [(m["talk"]["id"], m["session"]["title"]) for m in result["matched"]]


def why_s(result):
    return [(u["session"]["title"], u["reason"]) for u in result["unmatched_sessions"]]


def why_t(result):
    return [(u["talk"]["id"], u["reason"]) for u in result["unmatched_talks"]]


def show(result):
    return f"matched={ids(result)} sessions={why_s(result)} talks={why_t(result)}"


# ── 1. normalise_title ───────────────────────────────────────────────────────
N = A.normalise_title
check("normalise_title folds case and drops punctuation", N("Hello, World!") == "hello world", repr(N("Hello, World!")))
check("normalise_title treats curly and straight apostrophes alike",
      N("Your Agent’s Next Thousand Tools") == N("Your Agent's Next Thousand Tools"),
      repr(N("Your Agent’s Next Thousand Tools")))
check("normalise_title treats curly and straight double quotes alike",
      N("The “Last Mile” of AI") == N('The "Last Mile" of AI') == "the last mile of ai", repr(N("The “Last Mile” of AI")))
check("normalise_title treats hyphen, en dash and em dash as a word break",
      N("Computer-Use — Agents – Now") == "computer use agents now", repr(N("Computer-Use — Agents – Now")))
check("normalise_title turns & into the word and", N("Provide & Develop") == N("provide and develop") == "provide and develop",
      repr(N("Provide & Develop")))
check("normalise_title collapses and strips whitespace", N("  Building \t AI\n Agents  ") == "building ai agents",
      repr(N("  Building \t AI\n Agents  ")))
check("normalise_title applies NFKC before folding", N("ＡＩ Ａgents") == "ai agents", repr(N("ＡＩ Ａgents")))
check("normalise_title keeps digits", N("GPT-4 in 2026") == "gpt 4 in 2026", repr(N("GPT-4 in 2026")))
check("normalise_title gives an empty string for None", N(None) == "", repr(N(None)))
check("normalise_title gives an empty string for an empty string", N("") == "", repr(N("")))
check("normalise_title never drops a word, so a dropped word gives a different string",
      N("Finding the world models") != N("Finding world models"), repr(N("Finding the world models")))

# ── 2. exact match, shape, ordering, identity ────────────────────────────────
s_a, s_b = ses("Building AI Agents: A Field Guide"), ses("Evals & Guardrails", ["John Roe"])
t_b, t_a = talk("vid00000002", "evals and guardrails!"), talk("vid00000001", "Building AI Agents: A Field Guide")
r = A.match_sessions([s_a, s_b], [t_b, t_a])
check("match_sessions returns exactly the three documented keys",
      isinstance(r, dict) and set(r) == {"matched", "unmatched_sessions", "unmatched_talks"}, repr(r))
check("an identical title matches", ("vid00000001", s_a["title"]) in ids(r), show(r))
check("a title differing only in case and punctuation matches", ("vid00000002", s_b["title"]) in ids(r), show(r))
check("matched is sorted by talk id, not by input order", [i for i, _ in ids(r)] == ["vid00000001", "vid00000002"], show(r))
check("a matched entry has exactly the keys talk and session", all(set(m) == {"talk", "session"} for m in r["matched"]),
      repr(r["matched"]))
check("matched carries the very talk and session objects passed in",
      len(r["matched"]) == 2 and r["matched"][0]["talk"] is t_a and r["matched"][0]["session"] is s_a
      and r["matched"][1]["talk"] is t_b and r["matched"][1]["session"] is s_b, show(r))
check("a full match leaves nothing unmatched", r["unmatched_sessions"] == [] and r["unmatched_talks"] == [], show(r))
s_x = dict(ses("Extra Keys Survive"), room="Hall B")
r = A.match_sessions([s_x], [talk("vid00000003", "Extra Keys Survive")])
check("extra session keys are carried through to the match",
      len(r["matched"]) == 1 and r["matched"][0]["session"].get("room") == "Hall B", show(r))

# ── 3. near misses stay unmatched ────────────────────────────────────────────
NEAR = [
    ("a dropped word", "Language Models, Inside Out: Finding the world models hidden in the weights",
     "Language Models, Inside Out: Finding world models hidden in the weights"),
    ("a shortened subtitle", "Beyond the Demo: Shipping Agents in Production and at Scale", "Beyond the Demo: Shipping Agents"),
    ("a dropped trailing parenthetical", "Shipping Agents in Production (What Breaks, What Scales, and Why)",
     "Shipping Agents in Production"),
    ("a talk title that is only a prefix of the session title", "Agents at Scale", "Agents"),
    ("a session title that is only a prefix of the talk title", "Agents", "Agents at Scale"),
]
for what, s_title, t_title in NEAR:
    r = A.match_sessions([ses(s_title)], [talk("vid00000010", t_title)])
    check(f"{what} is not a match", r["matched"] == [], show(r))
    check(f"{what} leaves the session no-talk and the talk no-session",
          why_s(r) == [(s_title, "no-talk")] and why_t(r) == [("vid00000010", "no-session")], show(r))
s1, s2, s3 = ses("Zeta Session"), ses("Alpha Session"), ses("Mid Session")
t1, t2 = talk("vid00000099", "Unrelated Upload One"), talk("vid00000011", "Unrelated Upload Two")
r = A.match_sessions([s1, s2, s3], [t1, t2])
check("unmatched sessions keep input order", [t for t, _ in why_s(r)] == ["Zeta Session", "Alpha Session", "Mid Session"], show(r))
check("unmatched talks keep input order", [i for i, _ in why_t(r)] == ["vid00000099", "vid00000011"], show(r))
check("unmatched entries carry the very objects passed in",
      len(r["unmatched_sessions"]) == 3 and r["unmatched_sessions"][0]["session"] is s1
      and len(r["unmatched_talks"]) == 2 and r["unmatched_talks"][0]["talk"] is t1, show(r))

# ── 4. ambiguity and the allowed tie-breaks ──────────────────────────────────
r = A.match_sessions([ses("State of AI Regulation")],
                     [talk("vid00000020", "State of AI Regulation"), talk("vid00000021", "State of AI Regulation")])
check("two uploads with the identical title for one session match nothing", r["matched"] == [], show(r))
check("two uploads with the identical title are both ambiguous, and so is the session",
      why_s(r) == [("State of AI Regulation", "ambiguous")]
      and why_t(r) == [("vid00000020", "ambiguous"), ("vid00000021", "ambiguous")], show(r))
r = A.match_sessions([ses("Opening Remarks", ["Jane Doe"], "2026-09-29"), ses("Opening Remarks", ["John Roe"], "2026-09-30")],
                     [talk("vid00000022", "Opening Remarks")])
check("two sessions with the same title and one talk match nothing", r["matched"] == [], show(r))
check("two sessions with the same title and one talk are all ambiguous",
      why_s(r) == [("Opening Remarks", "ambiguous")] * 2 and why_t(r) == [("vid00000022", "ambiguous")], show(r))
r = A.match_sessions([ses("State of AI Regulation", date="2026-09-30")],
                     [talk("vid00000023", "State of AI Regulation", pub="2026-02-11T09:00:00Z"),
                      talk("vid00000024", "State of AI Regulation", pub="2026-10-05T09:00:00Z")])
check("the date guard leaving exactly one candidate lets that one match",
      ids(r) == [("vid00000024", "State of AI Regulation")] and r["unmatched_sessions"] == [], show(r))
check("the upload the date guard rejected is not matched", "vid00000023" in [i for i, _ in why_t(r)], show(r))
fs_jane, fs_john = ses("Fireside Chat with Jane Doe", ["Jane Doe"]), ses("Fireside Chat with Jane Doe", ["John Roe"])
r = A.match_sessions([fs_john, fs_jane], [talk("vid00000025", "Fireside Chat with Jane Doe")])
check("among tied sessions, the one whose speaker's full name is in the talk title wins",
      len(r["matched"]) == 1 and r["matched"][0]["session"] is fs_jane and r["matched"][0]["talk"]["id"] == "vid00000025", show(r))
check("the tied session whose speaker is not named stays unmatched",
      len(r["unmatched_sessions"]) == 1 and r["unmatched_sessions"][0]["session"] is fs_john, show(r))


def pipe(title):  # "Title | anything" -> the title, with no speaker claim
    return [(title.split(" | ")[0], None)] if " | " in title else []


r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])],
                     [talk("vid00000026", "Intro to Agents | Panel"), talk("vid00000027", "Intro to Agents | Jane Doe")], variants=pipe)
check("among tied talks, the one whose title carries the speaker's full name wins",
      ids(r) == [("vid00000027", "Intro to Agents")] and r["unmatched_sessions"] == [], show(r))
check("the tied talk that does not name the speaker stays unmatched", [i for i, _ in why_t(r)] == ["vid00000026"], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])],
                     [talk("vid00000026", "Intro to Agents | Jane Doe Live"), talk("vid00000027", "Intro to Agents | Jane Doe")],
                     variants=pipe)
check("a tie the speaker name cannot break (both titles carry it) stays ambiguous on both sides",
      r["matched"] == [] and why_s(r) == [("Intro to Agents", "ambiguous")]
      and why_t(r) == [("vid00000026", "ambiguous"), ("vid00000027", "ambiguous")], show(r))

# ── 5. year scope ────────────────────────────────────────────────────────────
for y in (2025, None):
    r = A.match_sessions([ses("Year Scoped Talk")], [talk("vid00000030", "Year Scoped Talk", year=y)])
    check(f"a talk of year {y} with an equal title is not matched", r["matched"] == [], show(r))
    check(f"a talk of year {y} appears nowhere in the result", r["unmatched_talks"] == [], show(r))
    check(f"the session facing only a talk of year {y} is no-talk", why_s(r) == [("Year Scoped Talk", "no-talk")], show(r))
r = A.match_sessions([ses("Last Year's Session", date="2025-09-30")], [talk("vid00000031", "Last Year's Session")])
check("a session dated in another year is wrong-year", why_s(r) == [("Last Year's Session", "wrong-year")], show(r))
check("a session dated in another year never matches, even with an identical title", r["matched"] == [], show(r))
t25, t26 = talk("vid00000032", "Last Year's Session", year=2025), talk("vid00000033", "Last Year's Session", year=2026)
r = A.match_sessions([ses("Last Year's Session", date="2025-09-30")], [t25, t26], year=2025)
check("the year parameter selects the talks that take part", ids(r) == [("vid00000032", "Last Year's Session")], show(r))
check("with year=2025 a 2026 talk appears nowhere", r["unmatched_talks"] == [] and r["unmatched_sessions"] == [], show(r))
r = A.match_sessions([ses("This Year's Session", date="2026-09-30")], [talk("vid00000034", "This Year's Session", year=2025)], year=2025)
check("with year=2025 a session dated 2026 is wrong-year",
      r["matched"] == [] and why_s(r) == [("This Year's Session", "wrong-year")], show(r))

# ── 6. date guard ────────────────────────────────────────────────────────────
r = A.match_sessions([ses("Guarded Talk", date="2026-09-30")], [talk("vid00000040", "Guarded Talk", pub="2026-09-29T23:59:59Z")])
check("a talk published before the session date is not matched, even with an identical title", r["matched"] == [], show(r))
check("a talk published before the session date leaves the session no-talk and the talk no-session",
      why_s(r) == [("Guarded Talk", "no-talk")] and why_t(r) == [("vid00000040", "no-session")], show(r))
r = A.match_sessions([ses("Guarded Talk", date="2026-09-30")], [talk("vid00000041", "Guarded Talk", pub="2026-09-30T00:00:00Z")])
check("a talk published on the session date is a candidate", ids(r) == [("vid00000041", "Guarded Talk")], show(r))
r = A.match_sessions([ses("Guarded Talk", date="2026-09-30")], [talk("vid00000042", "Guarded Talk", pub=None)])
check("a talk with published_at None stays a candidate", ids(r) == [("vid00000042", "Guarded Talk")], show(r))

# ── 7. no speakers, no match ─────────────────────────────────────────────────
r = A.match_sessions([ses("Networking Mixer", [])], [talk("vid00000050", "Networking Mixer")])
check("a session without speakers never matches", r["matched"] == [], show(r))
check("a session without speakers is no-speakers", why_s(r) == [("Networking Mixer", "no-speakers")], show(r))
check("a talk whose title equals only a no-speaker session is no-session", why_t(r) == [("vid00000050", "no-session")], show(r))

# ── 8. variants and the prefix guard ─────────────────────────────────────────


def colon(title):  # "Name: Title" -> the title, the name being a speaker claim
    head, sep, rest = title.partition(": ")
    return [(rest, head)] if sep else []


r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000060", "Jane Doe: Intro to Agents")], variants=colon)
check("a variant whose prefix names the session's speaker matches", ids(r) == [("vid00000060", "Intro to Agents")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe", "John Roe"])], [talk("vid00000061", "Dr. Roe: Intro to Agents")], variants=colon)
check("a prefix that is an honorific and one speaker's surname is enough", ids(r) == [("vid00000061", "Intro to Agents")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000062", "Bob Smith: Intro to Agents")], variants=colon)
check("a variant whose prefix names somebody else does not match", r["matched"] == [], show(r))
check("a prefix naming somebody else gives talk speaker-conflict and session no-talk",
      why_t(r) == [("vid00000062", "speaker-conflict")] and why_s(r) == [("Intro to Agents", "no-talk")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000063", "Intro to Agents | X Conf 2026")], variants=pipe)
check("a variant with a None prefix needs no speaker corroboration", ids(r) == [("vid00000063", "Intro to Agents")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000064", "Jane Doe: Intro to Agents")], variants=None)
check("with variants=None a decorated title does not match", r["matched"] == [], show(r))
check("with variants=None a decorated title is a plain near miss",
      why_s(r) == [("Intro to Agents", "no-talk")] and why_t(r) == [("vid00000064", "no-session")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000065", "Intro to Agents")], variants=colon)
check("the title itself is still a candidate when variants are given", ids(r) == [("vid00000065", "Intro to Agents")], show(r))
# A prefix names people. Each of them has to be one of the session's speakers:
# a shared first name is a different person, and so is a co-speaker or a
# company the agenda does not list.
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])], [talk("vid00000066", "Jane Smith: Intro to Agents")], variants=colon)
check("a prefix sharing only a first name with the speaker does not match", r["matched"] == [], show(r))
check("a shared first name alone is a speaker-conflict",
      why_t(r) == [("vid00000066", "speaker-conflict")] and why_s(r) == [("Intro to Agents", "no-talk")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["John Roe"])], [talk("vid00000067", "John: Intro to Agents")], variants=colon)
check("a prefix that is only the speaker's first name does not match", r["matched"] == [], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe", "John Roe"])],
                     [talk("vid00000068", "Jane Doe & John Roe: Intro to Agents")], variants=colon)
check("a prefix naming two of the session's speakers matches", ids(r) == [("vid00000068", "Intro to Agents")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Dr. Jane Doe", "John Roe"])],
                     [talk("vid00000069", "jane doe: Intro to Agents")], variants=colon)
check("honorifics and case do not matter when comparing a prefix name", ids(r) == [("vid00000069", "Intro to Agents")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])],
                     [talk("vid00000070", "Jane Doe & Bob Smith: Intro to Agents")], variants=colon)
check("a prefix naming the speaker and somebody the agenda does not list is a speaker-conflict",
      r["matched"] == [] and why_t(r) == [("vid00000070", "speaker-conflict")], show(r))
r = A.match_sessions([ses("Intro to Agents", ["Jane Doe"])],
                     [talk("vid00000071", "Jane Doe, Acme: Intro to Agents")], variants=colon)
check("a prefix carrying a company the agenda does not name is a speaker-conflict",
      r["matched"] == [] and why_t(r) == [("vid00000071", "speaker-conflict")], show(r))

# ── 9. seed_videos ───────────────────────────────────────────────────────────
VA, VB, VC, VD = "aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc", "ddddddddddd"
m_a = {"talk": talk(VA, "Jane Doe: Intro to Agents"), "session": ses("Intro to Agents", ["Jane Doe"])}
m_b = {"talk": talk(VB, "Evals | Panel"), "session": ses("Evals", ["John Roe", "Ann Poe"])}
m_c = {"talk": talk(VC, "Not Enriched Yet"), "session": ses("Not Enriched Yet")}
m_d = {"talk": talk(VD, "Not In The Catalog"), "session": ses("Not In The Catalog")}
CATALOG = {
    VA: {"video_id": VA, "title": "Jane Doe: Intro to Agents (YouTube)", "duration_s": 1801, "label": "X Conf Day 1",
         "description": "d", "tags": ["t"], "published_at": "2026-10-07T12:00:00Z", "details_at": "2026-10-08T00:00:00Z"},
    VB: {"video_id": VB, "title": "Evals | Panel (YouTube)", "duration_s": 2702, "label": "X Conf Day 2",
         "description": "d", "tags": ["t"], "published_at": "2026-10-07T12:00:00Z", "details_at": "2026-10-08T00:00:00Z"},
    VC: {"video_id": VC, "title": "Not Enriched Yet", "duration_s": 600, "label": "X Conf Day 2"},
}
sv = A.seed_videos([m_d, m_c, m_b, m_a], CATALOG)
KEYS = {"video_id", "title", "duration_s", "label", "speakers", "session_title"}
check("seed_videos gives one entry per usable match, sorted by video_id", [e.get("video_id") for e in sv] == [VA, VB], repr(sv))
check("a seed entry has exactly the six documented keys", bool(sv) and all(set(e) == KEYS for e in sv), repr(sv))
check("a seed entry has no description, tags or published_at key",
      bool(sv) and not any({"description", "tags", "published_at"} & set(e) for e in sv), repr(sv))
e_a = sv[0] if sv else {}
check("a seed entry keeps the catalog record's title, not the agenda title",
      e_a.get("title") == "Jane Doe: Intro to Agents (YouTube)", repr(e_a))
check("a seed entry takes duration_s from the catalog record", e_a.get("duration_s") == 1801, repr(e_a))
check("a seed entry takes label from the catalog record", e_a.get("label") == "X Conf Day 1", repr(e_a))
check("a seed entry takes speakers from the session",
      e_a.get("speakers") == ["Jane Doe"] and len(sv) == 2 and sv[1].get("speakers") == ["John Roe", "Ann Poe"], repr(sv))
check("a seed entry records the agenda title as session_title", e_a.get("session_title") == "Intro to Agents", repr(e_a))
check("a match whose video id is not in the catalog gets no entry", VD not in [e.get("video_id") for e in sv], repr(sv))
check("a match whose catalog record has no details_at gets no entry", VC not in [e.get("video_id") for e in sv], repr(sv))
check("seed_videos of no matches is an empty list", A.seed_videos([], CATALOG) == [], repr(A.seed_videos([], CATALOG)))

# A seed replaces the talk's speakers. It may add names; it must never drop one
# the talk already has, so such a match is withheld and reported instead.


def having(m, speakers):
    return {"talk": {**m["talk"], "speakers": list(speakers)}, "session": m["session"]}


sv2 = A.seed_videos([having(m_b, ["John Roe", "Bob Smith"])], CATALOG)
check("a match whose talk has a speaker the agenda does not name gets no seed entry", sv2 == [], repr(sv2))
sv2 = A.seed_videos([having(m_b, ["John Roe"])], CATALOG)
check("a talk whose speakers are a subset of the agenda's is seeded with the agenda's list",
      [e.get("speakers") for e in sv2] == [["John Roe", "Ann Poe"]], repr(sv2))
sv2 = A.seed_videos([having(m_b, ["john roe", "Ann  Poe"])], CATALOG)
check("existing speakers are compared ignoring case and spacing", [e.get("video_id") for e in sv2] == [VB], repr(sv2))
wh = A.withheld([m_d, m_c, having(m_b, ["Bob Smith"]), m_a], CATALOG)
check("withheld lists every match that got no seed entry, with its reason, in input order",
      [(w["talk"]["id"], w["reason"]) for w in wh]
      == [(VD, "not-in-catalog"), (VC, "not-enriched"), (VB, "would-remove-speakers")], repr(wh))
check("withheld carries the very talk and session of the match",
      len(wh) == 3 and wh[1]["talk"] is m_c["talk"] and wh[1]["session"] is m_c["session"], repr(wh))
check("a seeded match is not withheld", A.withheld([m_a], CATALOG) == [], repr(A.withheld([m_a], CATALOG)))
rep_w = A.withheld_report(wh)
check("the withheld report names each title, its reason, and both speaker lists where speakers would be removed",
      all(x in rep_w for x in ("Not In The Catalog", "not-in-catalog", "Not Enriched Yet", "not-enriched",
                               "Evals | Panel", "would-remove-speakers", "Bob Smith", "John Roe")), rep_w)
check("the withheld report of nothing is empty", A.withheld_report([]) == "", repr(A.withheld_report([])))

# ── 10. build_seed ───────────────────────────────────────────────────────────


def fresh_utc(stamp, since):
    try:
        d = datetime.datetime.fromisoformat(stamp)
    except (TypeError, ValueError):
        return False
    return d.utcoffset() == datetime.timedelta(0) and since - datetime.timedelta(seconds=2) <= d


ARGS = ("x-conf", "X Conf 2026", 2026, "https://agenda.example/", "X Conf Channel")
OLD = "2026-01-02T03:04:05+00:00"
start = datetime.datetime.now(datetime.timezone.utc)
seed = A.build_seed(*ARGS, sv)
check("build_seed has the keys of the seed format, in order",
      list(seed) == ["conference", "channel", "label", "year", "source", "generated_at", "count", "videos"], repr(list(seed)))
check("build_seed puts each argument under its own key",
      (seed.get("conference"), seed.get("label"), seed.get("year"), seed.get("source"), seed.get("channel")) == ARGS
      and seed.get("videos") == sv, repr({k: v for k, v in seed.items() if k != "videos"}))
check("build_seed count equals the number of videos", seed.get("count") == len(sv) == 2, repr(seed.get("count")))
check("build_seed without previous stamps a fresh ISO-8601 UTC generated_at", fresh_utc(seed.get("generated_at"), start),
      repr(seed.get("generated_at")))
check("build_seed output is JSON-serialisable and round-trips", json.loads(json.dumps(seed, ensure_ascii=False)) == seed, repr(seed))
previous = dict(seed, generated_at=OLD)
again = A.build_seed(*ARGS, sv, previous=previous)
check("build_seed keeps previous generated_at when everything else is equal", again.get("generated_at") == OLD,
      repr(again.get("generated_at")))
check("a re-run against an equal previous seed is byte-identical",
      json.dumps(again, ensure_ascii=False, indent=1) == json.dumps(previous, ensure_ascii=False, indent=1), repr(again))
changed = A.build_seed(*ARGS, sv[:1], previous=previous)
check("build_seed does not keep previous generated_at when the videos differ",
      changed.get("generated_at") != OLD and fresh_utc(changed.get("generated_at"), start), repr(changed.get("generated_at")))
check("build_seed count follows the new videos when they differ", changed.get("count") == 1, repr(changed.get("count")))

# ── 11. unmatched_report ─────────────────────────────────────────────────────
ABC = "abcdefghijklmnopqrstuvwxyz"
S_WHY, T_WHY = ("wrong-year", "no-speakers", "no-talk", "ambiguous"), ("no-session", "ambiguous", "speaker-conflict")
RESULT = {
    "matched": [{"talk": talk(ABC[i] * 11, f"Matched upload {ABC[i] * 3}"), "session": ses(f"Matched session {ABC[i] * 3}")}
                for i in range(23)],
    "unmatched_sessions": [{"session": ses(f"Lonely session {ABC[i] * 4}"), "reason": S_WHY[i % 4]} for i in range(17)],
    "unmatched_talks": [{"talk": talk(ABC[i] * 10 + "Z", f"Lonely upload {ABC[i] * 5}"), "reason": T_WHY[i % 3]} for i in range(19)],
}
rep = A.unmatched_report("the-ai-conference", RESULT)
check("unmatched_report returns a string naming the conference slug", isinstance(rep, str) and "the-ai-conference" in rep, repr(rep)[:300])
check("unmatched_report states the three counts", all(n in rep for n in ("23", "17", "19")), repr(rep)[:300])
missing = [u["session"]["title"] for u in RESULT["unmatched_sessions"] if u["session"]["title"] not in rep]
check("unmatched_report lists every unmatched session title", not missing, f"missing: {missing}")
missing = [u["talk"]["title"] for u in RESULT["unmatched_talks"] if u["talk"]["title"] not in rep]
check("unmatched_report lists every unmatched talk title", not missing, f"missing: {missing}")
missing = [w for w in S_WHY + T_WHY if w not in rep]
check("unmatched_report names every reason that occurs", not missing, f"missing: {missing}")
check("unmatched_report is deterministic", A.unmatched_report("the-ai-conference", copy.deepcopy(RESULT)) == rep)

# ── 12. the first adapter: The AI Conference ─────────────────────────────────
sessions = A.parse_aiconference(FIXTURE.read_text(encoding="utf-8"))
by = {s["title"]: s for s in sessions}
titles = list(by)
check("the fixture parses to 14 sessions", len(sessions) == 14, f"{len(sessions)}: {titles}")
check("every parsed session has a title, a speakers list and a date",
      all(isinstance(s.get("title"), str) and isinstance(s.get("speakers"), list) and isinstance(s.get("date"), str) for s in sessions),
      repr(sessions)[:300])
first = sessions[0] if sessions else {}
check("the first session is Lisa Shen's Cloud Run talk on 2026-09-29",
      (first.get("title"), first.get("speakers"), first.get("date"))
      == ("Building Production-Ready AI Agents on Google Cloud Run", ["Lisa Shen"], "2026-09-29"), repr(first))
check("sessions stay in page order, so dates never go backwards",
      [s["date"] for s in sessions] == sorted(s["date"] for s in sessions), repr([s["date"] for s in sessions]))
check("the three days hold 3, 6 and 5 sessions",
      [[s["date"] for s in sessions].count(d) for d in ("2026-09-29", "2026-09-30", "2026-10-01")] == [3, 6, 5],
      repr([s["date"] for s in sessions]))
companies = by.get("Building AI Companies That Matter", {})
check("speakers are split on the middle dot and keep the curly apostrophe",
      companies.get("speakers") == ["Eric Ries", "Tim O’Reilly"] and companies.get("date") == "2026-09-30", repr(companies))
check("Startup Showdown has 11 speakers", len(by.get("Startup Showdown", {}).get("speakers", [])) == 11, repr(by.get("Startup Showdown")))
for placeholder in ("Day Zero Networking Mixer", "Closing Ice Cream Social powered by Dropbox"):
    check(f"the placeholder speaker line means no speakers for {placeholder}",
          placeholder in by and by[placeholder]["speakers"] == [], repr(by.get(placeholder)))
check("no session lists the placeholder Conference session as a speaker",
      not any("Conference session" in s["speakers"] for s in sessions))
check("an escaped ampersand is unescaped to a real &",
      any(t.endswith("to provide & develop their products/services") for t in titles) and not any("&amp;" in t for t in titles), repr(titles))
check("an escaped apostrophe is unescaped to a straight one",
      by.get("Your Agent's Next Thousand Tools", {}).get("speakers") == ["Mike Chambers"] and not any("&#" in t for t in titles), repr(titles))
check("the last day is 2026-10-01", by.get("Your Agent's Next Thousand Tools", {}).get("date") == "2026-10-01",
      repr(by.get("Your Agent's Next Thousand Tools")))

V = A.aiconference_variants
SHAPES = [
    ("Name: Title", "Lisa Shen: Building X", ("Building X", "Lisa Shen")),
    ("Name | Keynote: Title", "Mike Chambers | Keynote: Your Agent's Next Thousand Tools",
     ("Your Agent's Next Thousand Tools", "Mike Chambers")),
    ("Title | Panel", "The State of AI Regulation: Policy, Law, and Industry | Panel",
     ("The State of AI Regulation: Policy, Law, and Industry", None)),
    ("Title | The AI Conference 2026", "Startup Showdown | The AI Conference 2026", ("Startup Showdown", None)),
]
for shape, title, want in SHAPES:
    got = [tuple(v) for v in V(title)]
    check(f"aiconference_variants handles the shape {shape}", want in got, f"{title!r} -> {got}")
check("aiconference_variants splits at the first colon",
      ("Beyond the Demo: Shipping Agents", "Abbas Raza") in [tuple(v) for v in V("Abbas Raza: Beyond the Demo: Shipping Agents")],
      repr(V("Abbas Raza: Beyond the Demo: Shipping Agents")))
check("aiconference_variants gives [] for a plain title", V("Startup Showdown") == [], repr(V("Startup Showdown")))

PANEL = "The State of AI Regulation: Policy, Law, and Industry"
ABBAS = "Beyond the Demo: Shipping Computer-Use Agents in Production (What Breaks, What Scales, and Why)"
AMEISEN = "Language Models, Inside Out: Finding the world models hidden in the weights"
NORVIG = "Beyond the Breakthrough: What Comes Next for AI"
TALKS = [
    talk("e2e0000lisa", "Lisa Shen: Building Production-Ready AI Agents on Google Cloud Run", pub="2026-10-07T16:00:00Z"),
    talk("e2e0000mike", "Mike Chambers | Keynote: Your Agent's Next Thousand Tools", pub="2026-10-08T16:00:00Z"),
    talk("e2e000abbas", "Abbas Raza: Beyond the Demo: Shipping Computer-Use Agents in Production", pub="2026-10-08T16:00:00Z"),
    talk("e2e00ameisn", "Emmanuel Ameisen | Keynote: Language Models, Inside Out: Finding world models hidden in the weights",
         pub="2026-10-08T16:00:00Z"),
    talk("e2e00panel1", PANEL + " | Panel", pub="2026-10-09T16:00:00Z"),
    talk("e2e00panel2", PANEL + " | Panel", pub="2026-10-12T16:00:00Z"),
    talk("e2e00norvig", "Peter Norvig: " + NORVIG, pub="2026-02-14T16:00:00Z"),
    talk("e2e00show26", "Startup Showdown | The AI Conference 2026", pub="2026-10-09T16:00:00Z"),
    talk("e2e00lisa25", "Lisa Shen: Building Production-Ready AI Agents on Google Cloud Run", year=2025, pub="2025-10-07T16:00:00Z"),
]
r = A.match_sessions(sessions, TALKS, variants=A.aiconference_variants)
got_s, got_t = dict(why_s(r)), dict(why_t(r))
check("end to end, exactly the three unambiguous uploads match, sorted by id",
      ids(r) == [("e2e0000lisa", "Building Production-Ready AI Agents on Google Cloud Run"),
                 ("e2e0000mike", "Your Agent's Next Thousand Tools"), ("e2e00show26", "Startup Showdown")], show(r))
check("end to end, the upload without the trailing parenthetical stays unmatched",
      got_t.get("e2e000abbas") == "no-session" and got_s.get(ABBAS) == "no-talk", show(r))
check("end to end, the upload with a word missing stays unmatched",
      got_t.get("e2e00ameisn") == "no-session" and got_s.get(AMEISEN) == "no-talk", show(r))
check("end to end, the two identical panel uploads and their session are ambiguous",
      got_t.get("e2e00panel1") == got_t.get("e2e00panel2") == got_s.get(PANEL) == "ambiguous", show(r))
check("end to end, the February upload from the previous edition is rejected by the date guard",
      got_t.get("e2e00norvig") == "no-session" and got_s.get(NORVIG) == "no-talk", show(r))
check("end to end, the 2025 upload appears nowhere", "e2e00lisa25" not in got_t and "e2e00lisa25" not in [i for i, _ in ids(r)], show(r))
check("end to end, the two no-speaker sessions are no-speakers",
      got_s.get("Day Zero Networking Mixer") == got_s.get("Closing Ice Cream Social powered by Dropbox") == "no-speakers", show(r))
check("end to end, every session and every 2026 talk is accounted for exactly once",
      len(r["matched"]) + len(r["unmatched_sessions"]) == 14 and len(r["matched"]) + len(r["unmatched_talks"]) == 8, show(r))
# A recording that says it is another edition's is not this edition's session.
old = talk("vid00000199", "Startup Showdown | The AI Conference 2025", pub="2026-10-09T16:00:00Z")
check("the edition suffix of another year is not stripped",
      ("Startup Showdown", None) not in A.aiconference_variants(old["title"]), repr(A.aiconference_variants(old["title"])))
r = A.match_sessions(A.parse_aiconference(FIXTURE.read_text(encoding="utf-8")), [old], variants=A.aiconference_variants)
check("an upload titled for the 2025 edition does not take the 2026 session's speakers, whenever it was published",
      r["matched"] == [] and why_t(r) == [("vid00000199", "no-session")], show(r))

# ── 13. the seed override, through the real sync_catalog functions ───────────
CHAN = {"type": "channel", "url": "https://www.youtube.com/@x/videos", "label": "X Conf", "first": 400}
SEED = {"type": "videos", "seed": "x-2026.json", "url": "https://agenda.example/", "label": "X Conf", "year": 2026}
CONF = {"slug": "x-conf", "name": "X Conf", "sources": [CHAN, SEED]}
V1, V2 = "xconf2026v1", "xconf2026v2"
KEPT = ("title", "duration_s", "label", "description", "tags", "published_at")


def flat(vid, title):
    return {"video_id": vid, "title": title, "duration_s": 1800, "channel": "X Conf", "label": "X Conf", "year": 2026,
            "source_url": CHAN["url"]}


def enriched(vid, title):
    return dict(flat(vid, title), description=f"What enrich.py collected for {title}", tags=["agents"],
                published_at="2026-10-07T12:00:00Z", details_at="2026-10-08T00:00:00Z")


videos = {V1: enriched(V1, "Jane Doe: Intro to Agents"), V2: enriched(V2, "Bob Smith: Something Else")}
before = copy.deepcopy(videos)
pair = {"talk": talk(V1, "Jane Doe: Intro to Agents"), "session": ses("Intro to Agents", ["Jane Doe", "John Roe"])}
body = A.build_seed("x-conf", "X Conf", 2026, SEED["url"], "X Conf", A.seed_videos([pair], videos))
real_seeds = S.SEEDS
with tempfile.TemporaryDirectory() as tmp:
    S.SEEDS = pathlib.Path(tmp)
    try:
        (S.SEEDS / SEED["seed"]).write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
        found = S.enumerate_seed(SEED, CONF)
        check("enumerate_seed reads the one entry of a seed built by agenda.py", [f.get("video_id") for f in found] == [V1], repr(found))
        S.merge_source(videos, SEED, found)
        rec = videos.get(V1, {})
        check("(a) the seed fold sets the agenda's speakers on the enriched record", rec.get("speakers") == ["Jane Doe", "John Roe"], repr(rec))
        diff = {k: (before[V1].get(k), rec.get(k)) for k in KEPT if rec.get(k) != before[V1].get(k)}
        check("(a) the seed fold keeps title, duration_s, label, description, tags and published_at", not diff, f"changed: {diff}")
        check("a video the seed does not name is untouched by the seed fold", videos.get(V2) == before[V2], repr(videos.get(V2)))
        S.merge_source(videos, CHAN, [flat(V1, "Jane Doe: Intro to Agents"), flat(V2, "Bob Smith: Something Else")])
        S.merge_source(videos, SEED, S.enumerate_seed(SEED, CONF))
        rec = videos.get(V1, {})
        check("(b) after a channel re-enumeration and the seed fold, the record still has the seed's speakers",
              rec.get("speakers") == ["Jane Doe", "John Roe"], repr(rec))
        check("(b) after a channel re-enumeration and the seed fold, the record still has its description",
              rec.get("description") == before[V1]["description"], repr(rec))
        check("(b) the video the seed does not name still has no speakers and keeps its description",
              "speakers" not in videos.get(V2, {}) and videos.get(V2, {}).get("description") == before[V2]["description"],
              repr(videos.get(V2)))
    finally:
        S.SEEDS = real_seeds
check("the test restored sync_catalog.SEEDS", S.SEEDS == real_seeds, repr(S.SEEDS))

# ── 14. a rerun never drops a talk the seed already holds ────────────────────
# merge_source deletes every catalogue video of a seed that the seed no longer
# lists, so an entry falling out of the seed on a rerun would delete the talk.
P1 = {"video_id": VA, "title": "Jane Doe: Intro to Agents (YouTube)", "duration_s": 1801, "label": "X Conf Day 1",
      "speakers": ["Jane Doe", "John Roe"], "session_title": "Intro to Agents"}
P2 = {"video_id": VB, "title": "Evals | Panel (YouTube)", "duration_s": 2702, "label": "X Conf Day 2",
      "speakers": ["John Roe", "Ann Poe"], "session_title": "Evals"}
P3 = {"video_id": "zzzzzzzzzzz", "title": "Gone From The Corpus", "duration_s": 60, "label": "X Conf Day 2",
      "speakers": ["Sam Low"], "session_title": "Gone From The Corpus"}
PREV = {"conference": "x-conf", "channel": "X Conf", "label": "X Conf", "year": 2026, "source": "https://agenda.example/",
        "generated_at": "2026-11-01T00:00:00+00:00", "count": 3, "videos": [P1, P2, P3]}
carry = getattr(A, "carry_forward", None)
check("agenda.py has carry_forward(videos, previous, result, catalog_videos)", callable(carry))
if callable(carry):
    # VA matches again but would lose John Roe; VB no longer matches; P3's talk has left the corpus.
    m_less = {"talk": dict(talk(VA, "Jane Doe: Intro to Agents"), speakers=["Jane Doe", "John Roe"]),
              "session": ses("Intro to Agents", ["Jane Doe"])}
    res = {"matched": [m_less], "unmatched_sessions": [],
           "unmatched_talks": [{"talk": talk(VB, "Evals | Panel"), "reason": "no-session"}]}
    new = A.seed_videos(res["matched"], CATALOG)
    check("the rerun's own matches no longer include the withheld talk", new == [], repr(new))
    before_prev = copy.deepcopy(PREV)
    out, kept = carry(new, PREV, res, CATALOG)
    check("carry_forward keeps every previous entry missing from the new list, sorted by video_id",
          [e.get("video_id") for e in out] == [VA, VB, "zzzzzzzzzzz"], repr(out))
    check("a carried entry is the previous entry unchanged", out == [P1, P2, P3], repr(out))
    check("carry_forward does not change the previous seed it was given", PREV == before_prev)
    why = {k["entry"]["video_id"]: k["reason"] for k in kept}
    check("a carried entry whose match is now withheld carries the withheld reason", why.get(VA) == "would-remove-speakers", repr(why))
    check("a carried entry whose talk no longer matches carries the unmatched reason", why.get(VB) == "no-session", repr(why))
    check("a carried entry whose talk is no longer among the year's talks is not-in-corpus",
          why.get("zzzzzzzzzzz") == "not-in-corpus", repr(why))
    check("kept is in video_id order and names each carried entry once",
          [k["entry"]["video_id"] for k in kept] == [VA, VB, "zzzzzzzzzzz"], repr(kept))
    # A previous entry that is seeded again is replaced by the new entry, never doubled.
    m_more = {"talk": dict(talk(VA, "Jane Doe: Intro to Agents"), speakers=["Jane Doe", "John Roe"]),
              "session": ses("Intro to Agents", ["Jane Doe", "John Roe", "Ann Poe"])}
    res2 = {"matched": [m_more], "unmatched_sessions": [], "unmatched_talks": []}
    new2 = A.seed_videos(res2["matched"], CATALOG)
    out2, kept2 = carry(new2, {**PREV, "videos": [P1]}, res2, CATALOG)
    check("a previous entry that is seeded again is replaced by the new one, not doubled",
          [(e["video_id"], e["speakers"]) for e in out2] == [(VA, ["Jane Doe", "John Roe", "Ann Poe"])] and kept2 == [], repr(out2))
    check("carry_forward without a previous seed returns the new list and nothing kept",
          carry(new2, None, res2, CATALOG) == (new2, []), repr(carry(new2, None, res2, CATALOG)))
    rep = A.kept_report(kept) if callable(getattr(A, "kept_report", None)) else ""
    check("the kept report has the heading Kept from the previous seed, and each id with its reason",
          "Kept from the previous seed (3)" in rep and all(f"`{r}`" in rep and f"`{v}`" in rep for v, r in why.items()), repr(rep))
    check("the kept report of nothing is empty", callable(getattr(A, "kept_report", None)) and A.kept_report([]) == "")

# The same through run() and the real enumerate_seed / merge_source: seed, fold, change the agenda, rerun, fold.
V3 = "xconf2026v3"
RSEED = {"type": "videos", "seed": "x-conf-2026.json", "url": "https://agenda.example/", "label": "X Conf", "year": 2026}
RCONF = {"slug": "x-conf", "name": "X Conf", "sources": [CHAN, RSEED]}
rvideos = {V1: enriched(V1, "Jane Doe: Intro to Agents"), V2: enriched(V2, "Bob Smith: Something Else"),
           V3: enriched(V3, "Ann Poe: Evals")}


def ctalk(vid, title, speakers=()):
    return dict(talk(vid, title), conference="x-conf", speakers=list(speakers))


AGENDA1 = [ses("Intro to Agents", ["Jane Doe", "John Roe"]), ses("Evals", ["Ann Poe"])]
TALKS1 = [ctalk(V1, "Jane Doe: Intro to Agents"), ctalk(V2, "Bob Smith: Something Else"), ctalk(V3, "Ann Poe: Evals")]
# The agenda drops John Roe, renames Evals, and gains the session of V2.
AGENDA2 = [ses("Intro to Agents", ["Jane Doe"]), ses("Evaluations at Scale", ["Ann Poe"]), ses("Something Else", ["Bob Smith"])]
TALKS2 = [ctalk(V1, "Jane Doe: Intro to Agents", ["Jane Doe", "John Roe"]), ctalk(V2, "Bob Smith: Something Else"),
          ctalk(V3, "Ann Poe: Evals", ["Ann Poe"])]
state = {}
saved = (S.SEEDS, A.SEEDS, A.fetch, A.atu.load_registry, A.atu.load_talks, A.atu.load_catalog)
with tempfile.TemporaryDirectory() as tmp:
    S.SEEDS = A.SEEDS = pathlib.Path(tmp)
    A.ADAPTERS["x-conf"] = {"year": 2026, "url": RSEED["url"], "cache": "x.json", "parse": json.loads, "variants": colon}
    A.fetch = lambda slug, url, name, refresh=False: json.dumps(state["agenda"])
    A.atu.load_registry = lambda: {"conferences": [RCONF]}
    A.atu.load_talks = lambda: copy.deepcopy(state["talks"])
    A.atu.load_catalog = lambda slug: {"slug": slug, "videos": copy.deepcopy(rvideos)}
    seed_file = S.SEEDS / RSEED["seed"]
    try:
        state.update(agenda=AGENDA1, talks=TALKS1)
        _, seed1, _ = A.run("x-conf")
        check("run: the first run seeds the two matches", [v["video_id"] for v in seed1["videos"]] == [V1, V3], repr(seed1["videos"]))
        S.merge_source(rvideos, RSEED, S.enumerate_seed(RSEED, RCONF))
        folded = copy.deepcopy(rvideos)
        check("run: the fold gives both seeded talks their speakers",
              rvideos[V1].get("speakers") == ["Jane Doe", "John Roe"] and rvideos[V3].get("speakers") == ["Ann Poe"], repr(rvideos))

        state.update(agenda=AGENDA2, talks=TALKS2)
        first_bytes = seed_file.read_bytes()
        _, dry, _ = A.run("x-conf", dry_run=True)
        check("run: a dry run writes nothing", seed_file.read_bytes() == first_bytes)
        _, seed2, report2 = A.run("x-conf")
        by_id = {v["video_id"]: v for v in seed2["videos"]}
        was = {v["video_id"]: v for v in seed1["videos"]}
        check("run: a rerun keeps the entry whose match is now withheld (the agenda dropped one of its speakers)",
              by_id.get(V1) == was[V1], repr(by_id.get(V1)))
        check("run: a rerun keeps the entry whose talk no longer matches", by_id.get(V3) == was[V3], repr(by_id.get(V3)))
        check("run: a rerun still adds a new match, and the seed stays sorted by video_id",
              [v["video_id"] for v in seed2["videos"]] == [V1, V2, V3] and by_id.get(V2, {}).get("speakers") == ["Bob Smith"],
              repr(seed2["videos"]))
        check("run: count equals the number of entries, carried ones included", seed2.get("count") == len(seed2["videos"]) == 3,
              repr(seed2.get("count")))
        check("run: the dry run returned the same seed body as the real run",
              {k: v for k, v in dry.items() if k != "generated_at"} == {k: v for k, v in seed2.items() if k != "generated_at"})
        check("run: the written file is the returned seed", json.loads(seed_file.read_text(encoding="utf-8")) == seed2)
        check("run: the report lists both under Kept from the previous seed, each with its reason",
              "Kept from the previous seed (2)" in report2
              and f"`would-remove-speakers` Jane Doe: Intro to Agents (`{V1}`)" in report2
              and f"`no-session` Ann Poe: Evals (`{V3}`)" in report2, report2)
        S.merge_source(rvideos, RSEED, S.enumerate_seed(RSEED, RCONF))
        check("run: after the rerun and the fold, both kept talks are still in the catalogue", V1 in rvideos and V3 in rvideos,
              repr(sorted(rvideos)))
        check("run: after the rerun and the fold, the kept talks have the speakers and description they had",
              all(rvideos.get(v, {}).get(k) == folded[v].get(k) for v in (V1, V3) for k in ("speakers", "description", "title")),
              repr({v: rvideos.get(v) for v in (V1, V3)}))
        check("run: after the rerun and the fold, the new match has its speakers", rvideos.get(V2, {}).get("speakers") == ["Bob Smith"],
              repr(rvideos.get(V2)))
        second_bytes = seed_file.read_bytes()
        state.update(talks=[ctalk(V1, "Jane Doe: Intro to Agents", ["Jane Doe", "John Roe"]),
                            ctalk(V2, "Bob Smith: Something Else", ["Bob Smith"]), ctalk(V3, "Ann Poe: Evals", ["Ann Poe"])])
        A.run("x-conf")
        check("run: a third run on the same agenda leaves the seed byte-identical", seed_file.read_bytes() == second_bytes)
        # A talk that left the year's corpus altogether stays in the seed too.
        state.update(talks=[t for t in state["talks"] if t["id"] != V3])
        _, seed4, report4 = A.run("x-conf")
        check("run: an entry whose talk left the corpus is kept and reported as not-in-corpus",
              V3 in [v["video_id"] for v in seed4["videos"]] and f"`not-in-corpus` Ann Poe: Evals (`{V3}`)" in report4, report4)
    finally:
        S.SEEDS, A.SEEDS, A.fetch, A.atu.load_registry, A.atu.load_talks, A.atu.load_catalog = saved
        A.ADAPTERS.pop("x-conf", None)
check("the rerun test restored what it replaced",
      (S.SEEDS, A.SEEDS, A.fetch, A.atu.load_registry, A.atu.load_talks, A.atu.load_catalog) == saved and "x-conf" not in A.ADAPTERS)

# ── 15. Sessionize (ai-devcon-tessl) ─────────────────────────────────────────
FIX = pathlib.Path(__file__).parent / "fixtures" / "agenda"
tsess = A.parse_sessionize((FIX / "ai-devcon-tessl-2026-sessionize.json").read_text(encoding="utf-8"))
check("sessionize: service sessions are skipped, every other session is kept",
      len(tsess) == 6 and "Lunch" not in [x["title"] for x in tsess], repr([x["title"] for x in tsess]))
check("sessionize: speakers are resolved from ids to fullName, in the session's order",
      next(x for x in tsess if x["title"].startswith("From Pipelines"))["speakers"]
      == ["Stephane Jourdan", "Pini Reznik", "Maurilio Cometto", "Simon Rohrer"], repr(tsess))
check("sessionize: the date is the local day of startsAt", {x["date"] for x in tsess} == {"2026-06-01"}, repr(tsess))
check("sessionize: a session without speakers keeps an empty list",
      next(x for x in tsess if x["title"].startswith("Book Signing"))["speakers"] == [], repr(tsess))
TV = A.tessl_variants
check("tessl: 'Speaker - Title - AI Native DevCon June 2026' gives the title and the speaker claim",
      TV("Dana Lawson - Built for Humans. Now Agents Are Here. - AI Native DevCon June 2026")
      == [("Built for Humans. Now Agents Are Here.", "Dana Lawson")])
check("tessl: a title that itself holds ' - ' splits at the first one only",
      TV("Dave Farley - Vibe Coding - Is this really the best we can do? - AI Native DevCon June 2026")
      == [("Vibe Coding - Is this really the best we can do?", "Dave Farley")])
for suffix in ("AI DevCon 2026", "AI DevCon June 2026", "AI Native DevCon June 26", "DevCon26", "AI DevCon '26", "AI Native DevCon"):
    check(f"tessl: the edition suffix '{suffix}' is stripped", TV(f"Jane Doe - A Title - {suffix}") == [("A Title", "Jane Doe")],
          repr(TV(f"Jane Doe - A Title - {suffix}")))
for title in ("Jane Doe - A Title - AI DevCon 2025", "Jane Doe - A Title | DevCon Fall 2025", "Jane Doe - A Title",
              "A Title - AI Native DevCon June 2026"):
    check(f"tessl: no variant for {title!r} (other year, no suffix, or no speaker)", TV(title) == [], repr(TV(title)))
check("tessl: 'Skills Everywhere: AI Native DevCon London 2026' only offers a speaker claim the matcher checks",
      TV("Skills Everywhere: AI Native DevCon London 2026") == [("AI Native DevCon London 2026", "Skills Everywhere")],
      repr(TV("Skills Everywhere: AI Native DevCon London 2026")))
tt = [talk("tessl000001", "Dana Lawson - Built for Humans. Now Agents Are Here. - AI Native DevCon June 2026"),
      talk("tessl000002", "Marc Sloan - Agents on the canvas with tldraw - AI Native DevCon June 2026"),
      talk("tessl000003", "Skills are the new Code", pub="2026-05-30T12:00:00Z"),
      talk("tessl000004", "Stephane Jourdan, Simon Rohrer & Pini Reznik - From Pipelines to Prompts: Surviving the Shift to AI - AI DevCon '26")]
tr = A.match_sessions(tsess, tt, 2026, TV)
check("tessl: the speaker-prefixed upload matches its session", ("tessl000001", "Built for Humans. Now Agents Are Here.") in ids(tr), show(tr))
check("tessl: a prefix naming a person the agenda does not list is a speaker-conflict",
      ("tessl000002", "speaker-conflict") in why_t(tr), show(tr))
check("tessl: an upload older than the session does not match it", ("tessl000003", "no-session") in why_t(tr), show(tr))
check("tessl: a prefix naming a subset of the session's speakers matches",
      ("tessl000004", "From Pipelines to Prompts: Surviving the Shift to AI") in ids(tr), show(tr))

# 15b. The maintainer's answer of 2026-12-09: a colon byline, a cut edition
# suffix, and the D3 exception for titles YouTube cut at 100 characters.
def tv_has(title, want):
    return want in [tuple(v[:2]) for v in TV(title)]


def tv_start(title):  # the candidates TV offers for the start-of-title rule
    return [(v[0], v[1]) for v in TV(title) if len(v) > 3 and v[3] == "start"]


# Rule 1: "Speaker[s]: Title".
check("tessl rule 1: 'Speaker: Title' gives the title and the speaker claim",
      tv_has("Guy Podjarny: Building a Software Factory You Can Trust",
             ("Building a Software Factory You Can Trust", "Guy Podjarny")),
      repr(TV("Guy Podjarny: Building a Software Factory You Can Trust")))
check("tessl rule 1: every colon variant carries a speaker claim (none is a bare title)",
      all(v[1] is not None for v in TV("Harness Engineering: The Loops That Make Agents Trustworthy")),
      repr(TV("Harness Engineering: The Loops That Make Agents Trustworthy")))
c1s = [ses("Building a software factory you can trust.", ["Guy Podjarny"], "2026-11-03"),
       ses("Dark Factory Considered Harmful", ["Ray Myers"], "2026-11-04"),
       ses("The Loops That Make Agents Trustworthy", ["Jane Doe"], "2026-11-04")]
c1t = [talk("tesslcolon1", "Guy Podjarny: Building a Software Factory You Can Trust", pub="2026-11-08T12:00:00Z"),
       talk("tesslcolon2", "Steve Yegge: Dark Factory Considered Harmful", pub="2026-11-08T12:00:00Z"),
       talk("tesslcolon3", "Harness Engineering: The Loops That Make Agents Trustworthy", pub="2026-11-08T12:00:00Z")]
c1 = A.match_sessions(c1s, c1t, 2026, TV)
check("tessl rule 1: a colon byline naming the session's speaker matches",
      ("tesslcolon1", "Building a software factory you can trust.") in ids(c1), show(c1))
check("tessl rule 1: a colon byline naming somebody else is a speaker-conflict",
      ("tesslcolon2", "speaker-conflict") in why_t(c1), show(c1))
check("tessl rule 1: a colon prefix that is no speaker's name does not match",
      ("tesslcolon3", "speaker-conflict") in why_t(c1) and "The Loops That Make Agents Trustworthy" not in [s for _, s in ids(c1)],
      show(c1))

# Rule 2: an edition suffix cut by YouTube's 100-character limit.
BATEY = "Christopher Batey - Building Product Teams in the Age of AI: What We Had to Relearn Every Quarter -"
DUBNOV = "Tammuz Dubnov - When Our PM Started Writing Code: What Merge Rate Taught Us About AI Adoption - AI N"
MARSDEN = "Luke Marsden - Giving Every Agent Its Own Desktop: Lessons from Dogfooding HelixML - AI Native DevCo"
LOPOPOLO = "Ryan Lopopolo - Harness Engineering: How to Build Software When Humans Steer and Agents Execute"
for t_, want in ((BATEY, ("Building Product Teams in the Age of AI: What We Had to Relearn Every Quarter", "Christopher Batey")),
                 (DUBNOV, ("When Our PM Started Writing Code: What Merge Rate Taught Us About AI Adoption", "Tammuz Dubnov")),
                 (MARSDEN, ("Giving Every Agent Its Own Desktop: Lessons from Dogfooding HelixML", "Luke Marsden")),
                 (LOPOPOLO, ("Harness Engineering: How to Build Software When Humans Steer and Agents Execute", "Ryan Lopopolo"))):
    check(f"tessl rule 2: the cut suffix of a {len(t_)}-character title is stripped ({want[1]})",
          tv_has(t_, want), repr(TV(t_)))
SHORT_CUT = "Jane Doe - A Shorter Title About Agents - AI Native DevCo"
check("tessl rule 2: a title under 95 characters keeps a cut-looking suffix",
      not tv_has(SHORT_CUT, ("A Shorter Title About Agents", "Jane Doe")), repr(TV(SHORT_CUT)))
NOT_SUFFIX = "Jane Doe - Building Agents That Ship Real Software in Production Every Day of the Week - Panel Q"
check(f"tessl rule 2: a {len(NOT_SUFFIX)}-character tail that starts no edition suffix is not stripped",
      not tv_has(NOT_SUFFIX, ("Building Agents That Ship Real Software in Production Every Day of the Week", "Jane Doe")),
      repr(TV(NOT_SUFFIX)))
NOBY_CUT = "When Our PM Started Writing Code: What Merge Rate Taught Us About AI Adoption at Scale Today - AI N"
check(f"tessl rule 2: a {len(NOBY_CUT)}-character cut suffix without a speaker byline gives no bare title",
      all(v[1] is not None for v in TV(NOBY_CUT)), repr(TV(NOBY_CUT)))
c2s = [ses("Building Product Teams in the Age of AI: What We Had to Relearn Every Quarter", ["Christopher Batey"], "2026-06-01"),
       ses("When Our PM Started Writing Code: What Merge Rate Taught Us About AI Adoption", ["Somebody Else"], "2026-06-02")]
c2t = [talk("tesslcut001", BATEY), talk("tesslcut002", DUBNOV)]
c2 = A.match_sessions(c2s, c2t, 2026, TV)
check("tessl rule 2: a cut-suffix upload by the session's speaker matches",
      ("tesslcut001", "Building Product Teams in the Age of AI: What We Had to Relearn Every Quarter") in ids(c2), show(c2))
check("tessl rule 2: a cut-suffix upload by another speaker is a speaker-conflict",
      ("tesslcut002", "speaker-conflict") in why_t(c2), show(c2))

# Rule 3 (D3 exception): the cut title matches the start of the agenda title.
ROBERTS = "Katie Roberts - Stop Maintaining, Start Evolving: Applying AI-Native Practices to Brownfield Codebas"
WALTER = "May Walter - From Blind Spots to Merged PRs: Runtime Intelligence for Continuous Agentic Performance"
ROB_S = "Stop Maintaining, Start Evolving: Applying AI-Native Practices to Brownfield Codebases"
WAL_S = "From Blind Spots to Merged PRs: Runtime Intelligence for Continuous Agentic Performance Optimization"
check("tessl rule 3: a 95-100 character byline title offers its rest for the start rule",
      ("Stop Maintaining, Start Evolving: Applying AI-Native Practices to Brownfield Codebas", "Katie Roberts") in tv_start(ROBERTS),
      repr(TV(ROBERTS)))
check("tessl rule 3: a title under 95 characters offers nothing for the start rule",
      tv_start("Katie Roberts - Stop Maintaining, Start Evolving: Applying AI-Native Practices") == [],
      repr(TV("Katie Roberts - Stop Maintaining, Start Evolving: Applying AI-Native Practices")))
c3 = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02"), ses(WAL_S, ["May Walter"])],
                      [talk("tesslstart1", ROBERTS), talk("tesslstart2", WALTER)], 2026, TV)
check("tessl rule 3: a cut title matches the start of its speaker's agenda title (cut mid-word too)",
      ("tesslstart1", ROB_S) in ids(c3) and ("tesslstart2", WAL_S) in ids(c3), show(c3))
c3w = A.match_sessions([ses(ROB_S, ["Somebody Else"], "2026-06-02")], [talk("tesslstart1", ROBERTS)], 2026, TV)
check("tessl rule 3: the start rule does not match a session by another speaker",
      c3w["matched"] == [], show(c3w))
c3u = A.match_sessions([ses(ROB_S + " and More", ["Katie Roberts"])],
                       [talk("tesslstart3", "Katie Roberts - Stop Maintaining, Start Evolving: Applying AI-Native Practices")],
                       2026, TV)
check("tessl rule 3: a title under 95 characters never matches the start of an agenda title",
      c3u["matched"] == [], show(c3u))
c3t = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02"), ses(ROB_S + " at Scale", ["Katie Roberts"], "2026-06-02")],
                       [talk("tesslstart1", ROBERTS)], 2026, TV)
check("tessl rule 3: two sessions of the speaker that both qualify leave the talk unmatched and ambiguous",
      c3t["matched"] == [] and ("tesslstart1", "ambiguous") in why_t(c3t), show(c3t))
c3o = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02")],
                       [talk("tesslstart1", ROBERTS), talk("tesslexact1", ROB_S)], 2026, TV)
check("tessl rule 3: a session that has another candidate (an exact title) is not taken by the start rule",
      ids(c3o) == [("tesslexact1", ROB_S)], show(c3o))
c3d = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02")],
                       [talk("tesslstart1", ROBERTS), talk("tesslstart4", ROBERTS.replace("Codebas", "Code"))], 2026, TV)
check("tessl rule 3: two cut uploads qualifying for one session both stay unmatched",
      c3d["matched"] == [], show(c3d))
NOBYLINE = "Stop Maintaining, Start Evolving: Applying AI-Native Practices to Brownfield Codebases in the Fiel"
c3n = A.match_sessions([ses(NOBYLINE + "d of Agents", ["Katie Roberts"])], [talk("tesslstart5", NOBYLINE)], 2026, TV)
check(f"tessl rule 3: a {len(NOBYLINE)}-character title without a speaker prefix never matches by its start",
      c3n["matched"] == [], show(c3n))
SHORTREST = "Katherine Roberts, Jane Doe, John Roe, Max Mustermann, Erika Musterfrau & Pini Reznik - Agents Now"
c3r = A.match_sessions([ses("Agents Now and Then", ["Katherine Roberts", "Jane Doe", "John Roe", "Max Mustermann",
                                                   "Erika Musterfrau", "Pini Reznik"])],
                       [talk("tesslstart6", SHORTREST)], 2026, TV)
check(f"tessl rule 3: a rest under 30 characters never matches by its start ({len(SHORTREST)} characters)",
      c3r["matched"] == [], show(c3r))

# Review discussion S3, round 1.
# F1: an upload that fits two sessions still competes for each of them.
ROB_S2 = ROB_S.replace("Codebases", "Codebooks")
c3x = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02"), ses(ROB_S2, ["Katie Roberts"], "2026-06-02")],
                       [talk("tesslstart7", ROBERTS.replace("Codebas", "Code")), talk("tesslstart1", ROBERTS)], 2026, TV)
check("tessl rule 3: a session another cut upload also qualifies for (with a second session) is not taken",
      c3x["matched"] == [] and ("tesslstart1", "ambiguous") in why_t(c3x)
      and (ROB_S, "ambiguous") in why_s(c3x), show(c3x))
# F2: a recognised cut suffix means the talk title is whole: exact only.
for t_ in (DUBNOV, BATEY, MARSDEN):
    check(f"tessl rule 3: a title with a cut edition suffix is never offered for the start rule ({t_[:20]}…)",
          tv_start(t_) == [], repr(TV(t_)))
DUB_S = "When Our PM Started Writing Code: What Merge Rate Taught Us About AI Adoption"
c3s = A.match_sessions([ses(DUB_S + " at Scale", ["Tammuz Dubnov"], "2026-06-02")], [talk("tesslcut002", DUBNOV)], 2026, TV)
check("tessl rule 3: a cut-suffix upload does not match a longer agenda title by its start",
      c3s["matched"] == [], show(c3s))
# F3: a colon byline gets both truncation rules too.
ROB_COLON = ROBERTS.replace("Katie Roberts - ", "Katie Roberts: ")
DUB_COLON = DUBNOV.replace("Tammuz Dubnov - ", "Tammuz Dubnov: ")
check("tessl rule 2: a colon byline with a cut edition suffix gives the whole title",
      tv_has(DUB_COLON, (DUB_S, "Tammuz Dubnov")) and tv_start(DUB_COLON) == [], repr(TV(DUB_COLON)))
check(f"tessl rule 3: a {len(ROB_COLON)}-character colon byline title offers its rest for the start rule",
      (ROB_COLON.split(": ", 1)[1], "Katie Roberts") in tv_start(ROB_COLON), repr(TV(ROB_COLON)))
c3c = A.match_sessions([ses(ROB_S, ["Katie Roberts"], "2026-06-02"), ses(DUB_S, ["Tammuz Dubnov"], "2026-06-02")],
                       [talk("tesslcolon4", ROB_COLON), talk("tesslcolon5", DUB_COLON)], 2026, TV)
check("tessl rules 2-3: colon bylines match by a cut suffix and by the start rule",
      ("tesslcolon4", ROB_S) in ids(c3c) and ("tesslcolon5", DUB_S) in ids(c3c), show(c3c))
c3cw = A.match_sessions([ses(ROB_S, ["Somebody Else"], "2026-06-02")], [talk("tesslcolon4", ROB_COLON)], 2026, TV)
check("tessl rule 3: a colon byline naming somebody else does not match by the start rule",
      c3cw["matched"] == [], show(c3cw))
# F4: a session from a second page names that page in its seed entry.
p_cat = {"tesslpage01": {"title": "x", "duration_s": 60, "label": "L", "details_at": "2026-06-10T00:00:00Z"},
         "tesslpage02": {"title": "y", "duration_s": 60, "label": "L", "details_at": "2026-06-10T00:00:00Z"}}
p_m = [{"talk": {"id": "tesslpage01", "speakers": []}, "session": dict(ses("x", ["Jane Doe"]), page="https://a/1")},
       {"talk": {"id": "tesslpage02", "speakers": []}, "session": dict(ses("y", ["Jane Doe"]), page="https://a/2")}]
p_v = {v["video_id"]: v for v in A.seed_videos(p_m, p_cat, "https://a/2")}
check("seed: a session from another page than the seed's source carries session_page; one from the source does not",
      p_v["tesslpage01"].get("session_page") == "https://a/1" and "session_page" not in p_v["tesslpage02"], repr(p_v))

ad = A.ADAPTERS["ai-devcon-tessl"]
check("tessl: the adapter reads both 2026 editions from Sessionize and never tessl.io",
      [u for u, _, _ in A.agenda_sources(ad)] == ["https://sessionize.com/api/v2/24edz0ti/view/All",
                                                  "https://sessionize.com/api/v2/dcbso6w5/view/All"]
      and all("tessl.io" not in u for u, _, _ in A.agenda_sources(ad)) and ad["year"] == 2026)

# ── 16. AI Council: the agenda links each recording ──────────────────────────
csess = A.parse_aicouncil((FIX / "ai-council-2026.html").read_text(encoding="utf-8"))
check("aicouncil: the talks are read from the joined flight chunks, the 2025 talk left out",
      [x["title"] for x in csess] == ["Great Infra for Background Agents", "What comes after Deep Learning?",
                                       "How we made Trail of Bits AI-Native (so far)", "Modern Inference for Modern Workloads",
                                       "A Talk Without a Recording"], repr([x["title"] for x in csess]))
check("aicouncil: speakers, companies and the video id come along",
      csess[0]["speakers"] == ["Neil Movva"] and csess[0]["companies"] == ["Sail Research"]
      and csess[0]["video_id"] == "Gpjr-PlehnQ" and csess[0]["date"] == "2026-05-12", repr(csess[0]))
check("aicouncil: a '$undefined' video id is no video id", csess[-1]["video_id"] is None, repr(csess[-1]))
CV = A.aicouncil_variants
check("aicouncil: 'Title | Company' gives the title with a company claim",
      CV("Great Infra for Background Agents | Sail") == [("Great Infra for Background Agents", None, "Sail")])
check("aicouncil: a title without ' | ' has no variant", CV("Great Infra for Background Agents") == [])
ct = [talk("Gpjr-PlehnQ", "Great Infra for Background Agents | Sail", pub="2026-06-16T12:00:00Z"),
      talk("otherid0001", "What comes after Deep Learning? | Together AI", pub="2026-06-16T12:00:00Z"),
      talk("otherid0002", "How we made Trail of Bits AI-Native (so far)", pub="2026-06-16T12:00:00Z"),
      talk("novid000001", "A Talk Without a Recording | NoVidCo", pub="2026-06-16T12:00:00Z")]
cr = A.match_sessions(csess, ct, 2026, CV)
check("aicouncil: a company spelt differently still matches when the agenda links this very video",
      ("Gpjr-PlehnQ", "Great Infra for Background Agents") in ids(cr), show(cr))
check("aicouncil: the right title and company on another video than the agenda links is a speaker-conflict",
      ("otherid0001", "speaker-conflict") in why_t(cr), show(cr))
check("aicouncil: the exact title on another video than the agenda links is a speaker-conflict too",
      ("otherid0002", "speaker-conflict") in why_t(cr), show(cr))
check("aicouncil: without a video id the company has to be the session's", ("novid000001", "A Talk Without a Recording") in ids(cr), show(cr))
check("aicouncil: the video id alone never makes a match (the title stays the key)",
      ("Modern Inference for Modern Workloads", "no-talk") in why_s(A.match_sessions(
          csess, [talk("B3axq9qPOVw", "Beyond the API: Modern Inference for Modern Workloads", pub="2026-06-16T12:00:00Z")], 2026, CV)))

# ── 17. company claims ───────────────────────────────────────────────────────
SC = A._same_company
for a_, b_, want in (("Microsoft AI", "Microsoft", True), ("DeepMind", "Google DeepMind", True), ("Google", "Google DeepMind", True),
                     ("Together AI", "Together AI", True), ("Uber", "Spotify", False), ("AI", "Together AI", False),
                     ("Labs", "Incept Labs", False), ("Deep", "DeepMind", False), ("Mind", "Google DeepMind", False), ("", "X", False)):
    check(f"same company: {a_!r} vs {b_!r} is {want}", SC(a_, b_) is want)
check("a company claim reads each side of the agenda's 'A / B'",
      A._names_company("Gemma", {"companies": ["Google DeepMind / Gemma"]})
      and A._names_company("Together AI", {"companies": ["Together AI / LightSeek"]}))
check("a session that lists no company vouches for none", not A._names_company("Discord", {"companies": []}))

# ── 18. Ray Summit: the vLLM schedule and the featured speakers ──────────────
vsess = A.parse_vllm_conference((FIX / "ray-summit-2026-vllm.html").read_text(encoding="utf-8"))
check("vllm: only articles after 'Conference schedule' are sessions (the speaker cards are not)",
      len(vsess) == 6 and all(x["speakers"] for x in vsess), repr([x["title"] for x in vsess]))
check("vllm: the day header gives the date, in the 2026 edition",
      [x["date"] for x in vsess] == ["2026-08-25"] * 3 + ["2026-08-26"] * 3, repr([x["date"] for x in vsess]))
check("vllm: 'Name (Company)' splits into the speaker and the company",
      vsess[0]["speakers"] == ["Woosuk Kwon", "Zachary Xi"] and vsess[0]["companies"] == ["Inferact"], repr(vsess[0]))
check("vllm: a company with a slash inside the brackets stays one company",
      vsess[2]["companies"] == ["PyTorch / Meta"] and vsess[2]["speakers"] == ["Richard Zou"], repr(vsess[2]))
check("vllm: a page without the schedule gives nothing", A.parse_vllm_conference("<html>no schedule</html>") == [])
rsess = A.parse_raysummit_speakers((FIX / "ray-summit-2026-anyscale.html").read_text(encoding="utf-8"))
check("ray summit: 'Presenting Keynote' cards and non-speaker entries are skipped",
      [x["title"] for x in rsess] == ["Scaling Machine Learning at Discord: Our Journey with Ray and Anyscale",
                                      "Apple Maps on Ray: Batch Inference and LLM Evaluation at Scale", "Ray and MAI-Thinking-1"],
      repr([x["title"] for x in rsess]))
check("ray summit: the affiliation is the company; a speaker without one has none",
      rsess[2]["companies"] == ["Microsoft"] and rsess[0]["companies"] == [] and rsess[1]["speakers"] == ["Jack Li"], repr(rsess))
check("ray summit: the first day of the summit stands in for the date", {x["date"] for x in rsess} == {"2026-08-24"})
RV = A.raysummit_variants
check("ray summit: 'Title | Company | Ray Summit 2026' gives the title with a company claim",
      RV("Ray and MAI-Thinking-1 | Microsoft AI | Ray Summit 2026") == [("Ray and MAI-Thinking-1", None, "Microsoft AI")])
check("ray summit: 'Title | Ray Summit 2026' gives the title alone", RV("A Talk | Ray Summit 2026") == [("A Talk", None)])
for title in ("A Talk | Capital One | Ray Summit 2025", "A Talk | Ray Summit 2025", "A Talk | Apple"):
    check(f"ray summit: no variant for {title!r}", RV(title) == [], repr(RV(title)))
rt = [talk("raysummit01", "Ray and MAI-Thinking-1 | Microsoft AI | Ray Summit 2026", pub="2026-09-17T12:00:00Z"),
      talk("raysummit02", "Apple Maps on Ray: Batch Inference and LLM Evaluation at Scale | Uber | Ray Summit 2026", pub="2026-09-17T12:00:00Z"),
      talk("raysummit03", "Scaling Machine Learning at Discord: Our Journey with Ray and Anyscale | Discord | Ray Summit 2026",
           pub="2026-09-17T12:00:00Z"),
      talk("raysummit04", "State of vLLM 2026 | Inferact | Ray Summit 2026", pub="2026-09-17T12:00:00Z"),
      talk("raysummit05", "PyTorch <3 vLLM | Ray Summit 2025", pub="2026-09-17T12:00:00Z")]
rr = A.match_sessions(vsess + rsess, rt, 2026, RV)
check("ray summit: the company claim matches a spelling of the speaker's company", ("raysummit01", "Ray and MAI-Thinking-1") in ids(rr), show(rr))
check("ray summit: another company on the right title is a speaker-conflict", ("raysummit02", "speaker-conflict") in why_t(rr), show(rr))
check("ray summit: a session without a company vouches for no company claim", ("raysummit03", "speaker-conflict") in why_t(rr), show(rr))
check("ray summit: a vLLM schedule session matches", ("raysummit04", "State of vLLM 2026") in ids(rr), show(rr))
check("ray summit: another edition's suffix is not stripped", ("raysummit05", "no-session") in why_t(rr), show(rr))
check("ray summit: each page has its own parser",
      [p for _, _, p in A.agenda_sources(A.ADAPTERS["ray-summit"])] == [A.parse_vllm_conference, A.parse_raysummit_speakers])
check("agenda_sources: a one-page adapter is its url, cache and parse",
      A.agenda_sources(A.ADAPTERS["the-ai-conference"])
      == [(A.ADAPTERS["the-ai-conference"]["url"], "agenda-app.html", A.parse_aiconference)])

# ── Sched (kubecon, lf-ai-dev, mcp-dev-summit) ───────────────────────────────
SCHED = pathlib.Path(__file__).parent / "fixtures" / "agenda" / "sched-2026.html"
ssess = A.parse_sched(SCHED.read_text(encoding="utf-8"))
sby = {x["title"]: x for x in ssess}
check("sched: every block of the fixture is a session", len(ssess) == 9, repr([x["title"] for x in ssess]))
check("sched: the byline is cut off the title, the page's own title kept",
      "Clients? Servers? Agents? The Beautiful Asymmetry of the MCP Spec" in sby
      and sby["Clients? Servers? Agents? The Beautiful Asymmetry of the MCP Spec"]["sched_title"].endswith(" - Rohit Ganguly, Descope"))
check("sched: speakers come from the person blocks",
      sby["Beyond the Sandbox: Security at the Host Layer"]["speakers"] == ["Lorenzo Verna", "Pietro Valfrè"])
check("sched: the date is read even with a padded day ('April  1, 2026')",
      sby["Workshop Check-In (Registered Workshop Attendees Only)"]["date"] == "2026-04-01"
      and sby["Peeking Into the GPU Black Box: Continuous Profiling on Kubernetes With eBPF"]["date"] == "2026-03-25")
check("sched: a break lists nobody", sby["Workshop Check-In (Registered Workshop Attendees Only)"]["speakers"] == [])
check("sched: a ' - ' tail that names no speaker is part of the title",
      "Sponsor Activity - Meet AWS Open Source at MCP Dev Summit" in sby)
check("sched: a bracketed note after the byline goes with it",
      "Workshop: Architecting Agentic Engineering Loops With MCP" in sby
      and sby["Workshop: Architecting Agentic Engineering Loops With MCP"]["companies"] == ["pulse mcp"])
oss = sby["From Active To Archive: Shepherding Repositories Through Their Sunset"]
check("sched: 'A, B & C, Co1; D, Co2' gives the companies and no person as a company",
      oss["companies"] == ["cms gov", "independent"] and len(oss["speakers"]) == 5, repr(oss))
check("sched: two people at two companies", sby["DNS Tracing & Metrics Via eBPF in OpenTelemetry"]["companies"] == ["causely", "grafana labs"])
SV = A.sched_variants
check("sched: 'Title - Names, Company' gives the title with a byline claim",
      SV("Combine Skills and MCP To Close the Context Gap - Pedro Rodrigues, Supabase")
      == [("Combine Skills and MCP To Close the Context Gap", "Pedro Rodrigues, Supabase", None, "byline")])
check("sched: 'Title- Names' (no space before the dash) is a byline too",
      SV("DNS Tracing & Metrics Via eBPF in OpenTelemetry- Endre Sara, Causely & Nikola Grcevski, Grafana Labs")[0][:2]
      == ("DNS Tracing & Metrics Via eBPF in OpenTelemetry", "Endre Sara, Causely & Nikola Grcevski, Grafana Labs"))
check("sched: a hyphenated name is not a byline", SV("Kubernetes for Jan-Philip") == [])
check("sched: the last ' - ' is the byline",
      SV("Foo - Bar - Jane Doe")[0][:2] == ("Foo - Bar", "Jane Doe"))
KE, KF = "KubeCon EU 2026", "Cloud Native AI + Kubeflow Day 2026"


def stalk(vid, title, edition=None, pub="2026-06-03T12:00:00Z"):
    return dict(talk(vid, title, pub=pub), edition=edition)


s_in = [dict(x, edition=KE) if x["date"] == "2026-03-25" else x for x in ssess]
st = [stalk("sched01", "Automating MCP Server Testing: Engineering Reliability for Agentic Systems - Neethu Elizabeth Simon"),
      stalk("sched02", "Beyond the Sandbox: Security at the Host Layer - Lorenzo Verna & Pietro Valfrè, Denied"),
      stalk("sched03", "Clients? Servers? Agents? The Beautiful Asymmetry of the MCP Spec - Jane Roe, Descope"),
      stalk("sched04", "Clients? Servers? Agents? The Beautiful Asymmetry of the MCP Spec - Rohit Ganguly, Acme"),
      stalk("sched05", "DNS Tracing & Metrics Via eBPF in OpenTelemetry- Endre Sara, Causely & Nikola Grcevski, Grafana Labs", KE),
      stalk("sched06", "Peeking Into the GPU Black Box: Continuous Profiling on Kubernetes With eBPF - Zahari Dichev, Buoyant", KF),
      stalk("sched07", "Peeking Into the GPU Black Box: Continuous Profiling on... Zahari Dichev", KE),
      stalk("sched08", "Workshop: Architecting Agentic Engineering Loops With MCP", pub="2026-03-01T12:00:00Z"),
      stalk("sched09", "From Active To Archive: Shepherding Repositories Through Their Sunset - Dawn Foster, Independent"),
      stalk("sched10", "From Active To Archive: Shepherding Repositories Through Their Sunset - Dawn Foster, Natalia Luzuriaga, Remy DeCausemaker"),
      stalk("sched11", "Beyond the Sandbox: Security at the Host Layer - Pietro")]
sr = A.match_sessions(s_in, st, 2026, SV)
check("sched: a byline without the company matches", ("sched01", "Automating MCP Server Testing: Engineering Reliability for Agentic Systems") in ids(sr), show(sr))
check("sched: an upload of the page's own title matches", ("sched02", "Beyond the Sandbox: Security at the Host Layer") in ids(sr), show(sr))
check("sched: somebody else in the byline is a speaker-conflict", ("sched03", "speaker-conflict") in why_t(sr), show(sr))
check("sched: a company the agenda does not print is a speaker-conflict", ("sched04", "speaker-conflict") in why_t(sr), show(sr))
check("sched: people at two companies match when both are the agenda's", ("sched05", "DNS Tracing & Metrics Via eBPF in OpenTelemetry") in ids(sr), show(sr))
check("sched: another event's upload never pairs with this event's session (edition)", ("sched06", "no-session") in why_t(sr), show(sr))
check("sched: a title cut with '...' before its speaker matches the start of the agenda title (D3 exception)",
      ("sched07", "Peeking Into the GPU Black Box: Continuous Profiling on Kubernetes With eBPF") in ids(sr), show(sr))
check("sched: an upload before the session is not its recording", ("sched08", "no-session") in why_t(sr), show(sr))
check("sched: one speaker of five, with the agenda's company, matches",
      ids(A.match_sessions(s_in, [st[8]], 2026, SV))
      == [("sched09", "From Active To Archive: Shepherding Repositories Through Their Sunset")])
check("sched: two uploads of one session are both ambiguous", ("sched09", "ambiguous") in why_t(sr) and ("sched10", "ambiguous") in why_t(sr), show(sr))
check("sched: a first name alone in the byline is somebody else", ("sched11", "speaker-conflict") in why_t(sr), show(sr))

# The "..." rule (second D3 exception, maintainer's answer of 2026-12-09):
# "Head... Names" may match the start of the bare agenda title.
CUT_S = "Addressing Non-Deterministic Scheduling: Introducing a Simulator for Batch Workloads"
CUT_SP = ["Ajay Sundar Karuppasamy", "Sreeram Venkitesh", "Karthik Narayanan", "Priyanka Saggu"]
GB_S = "A Deep Dive on How To Leverage the NVIDIA GB200 for Ultra-Fast Training"
GB_SP = ["Kevin Klues", "Jan-Philip Gehrcke"]
KUT = "Addressing Non-Deterministic Scheduling: Introducing... Ajay K, Sreeram V, Karthik N & Priyanka S"
GBT = "A Deep Dive on How To Leverage the NVIDIA GB200 for Ultra-Fast... Kevin Klues & Jan-Philip Gehrcke"


def cses(title, speakers, edition=KE, date="2026-03-24"):
    return dict(ses(title, speakers, date), edition=edition)


def cut_ids(sessions, talks):
    r = A.match_sessions(sessions, talks, 2026, SV)
    return ids(r), why_t(r), r


check("sched cut: the variant offers the head and the names after the last '...'",
      ("Addressing Non-Deterministic Scheduling: Introducing", "Ajay K, Sreeram V, Karthik N & Priyanka S", None, "cut") in SV(KUT), repr(SV(KUT)))
check("sched cut: a title without '...' offers no cut claim",
      [v for v in SV("Peeking Into the GPU Black Box - Zahari Dichev") if v[3] == "cut"] == [])
check("sched cut: '...' with nothing after it offers no cut claim",
      [v for v in SV("Installed an MCP Server... ") if v[3] == "cut"] == [])
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut01", GBT, KE)])
check("sched cut: full names after '...' match", ("cut01", GB_S) in i_, show(r_))
i_, w_, r_ = cut_ids([cses(CUT_S, CUT_SP)], [stalk("cut02", KUT, KE)])
check("sched cut: short 'First L' names ('Ajay K' for Ajay Sundar Karuppasamy) match", ("cut02", CUT_S) in i_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut03", GBT.replace("Kevin Klues", "Kevin Smith"), KE)])
check("sched cut: a name that is not a speaker rejects the pair", i_ == [] and ("cut03", "no-session") in w_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut04", GBT.replace("Kevin Klues", "Kevin X"), KE)])
check("sched cut: a short name whose initial is not the speaker's surname rejects", i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut05", GBT.replace("Jan-Philip Gehrcke", "Kevin K"), KE)])
check("sched cut: two names for one speaker reject (each a different speaker)", i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut06", GBT.replace("Kevin Klues & Jan-Philip Gehrcke", "Kevin"), KE)])
check("sched cut: a first name alone in a short title is not a cut-off name", i_ == [], show(r_))
LEONA = "Cloud Native Theater | EnvoyCon: The End of a Deprecated Era... Erica H, Kateryna N, Yan A, Rohit A & Leona"
LEONA_S = "Cloud Native Theater | EnvoyCon: The End of a Deprecated Era and the Start of the Next"
LEONA_SP = ["Erica Hughberg", "Kateryna Nezdolii", "Yan Avlasov", "Rohit Agrawal", "Leonardo Mazzocchi"]
i_, w_, r_ = cut_ids([cses(LEONA_S, LEONA_SP)], [stalk("cut07", LEONA, KE)])
check(f"sched cut: the last name of a {len(LEONA)}-character title may be cut to the start of a first name",
      ("cut07", LEONA_S) in i_, show(r_))
i_, w_, r_ = cut_ids([cses(LEONA_S, LEONA_SP)], [stalk("cut08", LEONA.replace("Leona", "Mazzo"), KE)])
check("sched cut: a cut-off name must start the first name, not the surname", i_ == [], show(r_))
SHORTH = "Kubeflow in Cloud Native AI... Johnu G"
i_, w_, r_ = cut_ids([cses("Kubeflow in Cloud Native AI: Orchestrating Pipelines", ["Johnu George"])], [stalk("cut09", SHORTH, KE)])
check(f"sched cut: a head under 30 characters never matches ({len(A.normalise_title(SHORTH.split('...')[0]))})",
      i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP), cses(GB_S + " at Scale", GB_SP, date="2026-03-25")], [stalk("cut10", GBT, KE)])
check("sched cut: two sessions qualify, nothing is matched (ambiguous)",
      i_ == [] and ("cut10", "ambiguous") in w_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut11", GBT, KE), stalk("cut12", GBT.replace("Kevin Klues & ", ""), KE)])
check("sched cut: two uploads for one session, neither is matched",
      i_ == [] and ("cut11", "ambiguous") in w_ and ("cut12", "ambiguous") in w_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut13", GBT, KE), stalk("cut14", GB_S + " - Kevin Klues", KE)])
check("sched cut: a session another upload has by its exact title is not taken by the cut rule",
      i_ == [("cut14", GB_S)], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut15", GBT, KF)])
check("sched cut: another edition's upload never matches", i_ == [] and ("cut15", "no-session") in w_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut16", GBT, KE, pub="2026-03-01T12:00:00Z")])
check("sched cut: an upload before the session never matches", i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses("Something Else Entirely About GPUs and Training", GB_SP)],
                     [stalk("cut17", GBT.replace("...", " Clusters..."), KE)])
check("sched cut: a head that is not the start of the agenda title never matches", i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut18", GBT.replace("Kevin Klues & Jan-Philip Gehrcke", "Kevin K & Jan-Philip G"), KE)])
check("sched cut: 'First L' keeps a hyphenated first name whole ('Jan-Philip G' for Jan-Philip Gehrcke)",
      ("cut18", GB_S) in i_, show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [stalk("cut19", GBT.replace("Kevin Klues & Jan-Philip Gehrcke", "Kevin Klues & Jan G"), KE)])
check("sched cut: 'Jan G' is not Jan-Philip Gehrcke (the first name must be equal)", i_ == [], show(r_))
i_, w_, r_ = cut_ids([cses(GB_S, ["Kevin Klues"])], [stalk("cut20", GBT.replace(" & Jan-Philip Gehrcke", " [and John Roe]"), KE)])
check("sched cut: a bracketed tail after '...' is read as names and rejects (not dropped as a note)", i_ == [], show(r_))
nodate = stalk("cut21", GBT, KE)
nodate.pop("published_at")
i_, w_, r_ = cut_ids([cses(GB_S, GB_SP)], [nodate])
check("sched cut: an upload without a publication date never matches by the cut rule", i_ == [], show(r_))
check("sched cut: an upload '...Or Not - Name, Company' is read as a byline, not a cut",
      not A._cut_names("Or Not - Lahari Chowtoori, Amazon Web Services", ["Lahari Chowtoori"], 97))
check("sched: the three Sched adapters share one parser and one variants function",
      {A.ADAPTERS[c]["parse"] for c in ("kubecon", "lf-ai-dev", "mcp-dev-summit")} == {A.parse_sched}
      and {A.ADAPTERS[c]["variants"] for c in ("kubecon", "lf-ai-dev", "mcp-dev-summit")} == {A.sched_variants})
check("sched: each adapter ties its page to its playlist label",
      all(set(A.ADAPTERS[c]["editions"]) == {A.ADAPTERS[c]["url"]} for c in ("kubecon", "lf-ai-dev", "mcp-dev-summit")))

# --- S5: TMLS speaker cards, pretalx (PyData), AI Engineer sessions.json ----------

def sid(sessions, talks, variants=None):
    r = A.match_sessions(sessions, talks, 2026, variants)
    return sorted((m["talk"]["id"], tuple(m["session"]["speakers"])) for m in r["matched"]), r


TM = A.parse_tmls_speakers((FIX / "tmls-2026-speakers.html").read_text(encoding="utf-8"))
TMT = {s["title"]: s for s in TM}
check("tmls: three speaker cards with a title are three sessions; a link without a card is none", len(TM) == 3, TM)
check("tmls: a page without the 'Meet 2026 TMLS Speakers' heading is another edition and yields nothing (review F6)",
      A.parse_tmls_speakers((FIX / "tmls-2026-speakers.html").read_text(encoding="utf-8").replace("2026 TMLS", "2027 TMLS")) == [])
check("tmls: the 2026 phrase outside the h1 (a stale description) is not the edition (review F6, round 2)",
      A.parse_tmls_speakers((FIX / "tmls-2026-speakers.html").read_text(encoding="utf-8").replace("<h1>Meet 2026 TMLS Speakers</h1>", '<h1>Meet 2027 TMLS Speakers</h1><meta content="Meet 2026 TMLS Speakers">')) == [])
BNLP = "Beyond NLP: Technical Challenges in Building a Foundation Model for Sequential Event Data"
check("tmls: two cards with one title are one session with both speakers, in page order",
      TMT.get(BNLP, {}).get("speakers") == ["Alvin Li", "Jennifer Yu"], TMT.get(BNLP))
_tm_page = (FIX / "tmls-2026-speakers.html").read_text(encoding="utf-8")
_tm_at = _tm_page.rfind(BNLP)   # Jennifer Yu's card: the same title with other capitals
TMC = A.parse_tmls_speakers(_tm_page[:_tm_at] + BNLP.replace("Sequential Event Data", "sequential event data") + _tm_page[_tm_at + len(BNLP):])
check("tmls: two cards whose titles differ only in case are one session, with the first card's title (S5 discussion 2, F3)",
      _tm_page.count(BNLP) == 2 and len(TMC) == 3
      and [s["speakers"] for s in TMC if A.normalise_title(s["title"]) == A.normalise_title(BNLP)] == [["Alvin Li", "Jennifer Yu"]]
      and BNLP in {s["title"] for s in TMC}, TMC)
check("tmls: 'Databricks, Anyscale' on a card is two companies",
      TMT.get("An Open AI Stack", {}).get("companies") == ["Databricks", "Anyscale"], TMT.get("An Open AI Stack"))
check("tmls: every session carries the first day (the cards give none)", {s["date"] for s in TM} == {"2026-06-16"})
i_, r_ = sid(TM, [talk("tm1", "An Open AI Stack", pub="2026-08-11T12:00:00Z"),
                  talk("tm2", "Agentic Financial Reasoning with Knowledge Graphs and LLMs", pub="2026-06-01T12:00:00Z"),
                  talk("tm3", "Beyond NLP: Technical Challenges", pub="2026-08-11T12:00:00Z")])
check("tmls: an exact title pairs; an upload before the summit or a shortened title does not",
      i_ == [("tm1", ("Ion Stoica",))], show(r_))
check("tmls: the adapter reads the speaker cards with no variants (exact title only)",
      A.ADAPTERS["mlops-world-tmls"]["parse"] is A.parse_tmls_speakers and A.ADAPTERS["mlops-world-tmls"]["variants"] is None)

PX = A.parse_pretalx((FIX / "pretalx-2026.json").read_text(encoding="utf-8"))
PXT = {s["title"]: s for s in PX}
BTO = "Build-to-own AI: Agentic Development for Humans"
check("pretalx: title, public names and the local date of each talk",
      PXT.get(BTO, {}).get("speakers") == ["Ines Montani"] and PXT[BTO]["date"] == "2026-07-24", PXT.get(BTO))
check("pretalx: a talk with two persons has both speakers",
      PXT.get("AI Colearner Platform for Adaptive Self-Learning", {}).get("speakers") == ["Ani Baghdasaryan", "Thomas Auger"])
check("pretalx: a lightning-talk block keeps no speakers (its person is the host)",
      PXT.get("Lightning Talks", {}).get("speakers") == [], PXT.get("Lightning Talks"))
def px_one(title, persons):
    return A.parse_pretalx(json.dumps({"schedule": {"conference": {"days": [{"rooms": {"R": [
        {"title": title, "date": "2026-06-05T10:00:00+01:00", "persons": [{"public_name": p} for p in persons]}]}}]}}}))[0]


for blk in ("Lightning Talks", "Lightning Talks 1", "lightning talks 2"):
    check(f"pretalx: the block {blk!r} keeps no speakers (S5 discussion 2, F6)", px_one(blk, ["NumFOCUS"])["speakers"] == [])
for one in ("How to Give a Lightning Talk", "Lightning Talks Considered Harmful"):
    check(f"pretalx: a talk titled {one!r} keeps its speaker (S5 discussion 2, F6)",
          px_one(one, ["Jane Doe"])["speakers"] == ["Jane Doe"])
PV = A.pydata_variants
i_, r_ = sid(PX, [talk("pd1", f"Keynote - {BTO}", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: 'Keynote - Title' pairs by the bare title", i_ == [("pd1", ("Ines Montani",))], show(r_))
LON = [dict(s, event=A.PYDATA_LONDON) for s in PX]
i_, r_ = sid(LON, [talk("pd2", f"Ines Montani - {BTO} | Pydata London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: 'Name - Title | Pydata London 26' pairs when the name is a speaker", i_ == [("pd2", ("Ines Montani",))], show(r_))
i_, r_ = sid(LON, [talk("pd3", f"Montani-{BTO} | PyData London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: 'Surname-Title' (no spaces) pairs by the surname", i_ == [("pd3", ("Ines Montani",))], show(r_))
i_, r_ = sid(LON, [talk("pd4", f"John Roe - {BTO} | Pydata London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: somebody else's name before the title rejects the pair", i_ == [] and dict(why_t(r_)).get("pd4") == "speaker-conflict", show(r_))
i_, r_ = sid(PX, [talk("pd5", f"{BTO} | Pydata London 25", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: another year's edition tag is not dropped", i_ == [], show(r_))
i_, r_ = sid(PX, [talk("pd6", "Lightning Talks | Pydata London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: a lightning-talk upload never pairs with the block", i_ == [], show(r_))
i_, r_ = sid([dict(ses("Model criticism with ArviZ", ["Oriol Abril Pla"], "2026-06-06"), event=A.PYDATA_PYCONDE)],
             [talk("pd7", "Oriol Abril-Pla - Model criticism with ArviZ [PyCon DE & PyData 2026]", pub="2026-08-04T12:00:00Z")], PV)
check("pydata: a hyphen inside the name ('Abril-Pla - ') splits at the spaced dash", i_ == [("pd7", ("Oriol Abril Pla",))], show(r_))
i_, r_ = sid(PX, [talk("pd9", f"Ines Montani - {BTO} | Pydata London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: a London-tagged upload never pairs with another event's session (review F2)", i_ == [], show(r_))
TWO = [dict(ses(BTO, ["Ines Montani"], "2026-06-06"), event=A.PYDATA_LONDON),
       dict(ses(BTO, ["Ines Montani"], "2026-04-15"), event=A.PYDATA_PYCONDE)]
i_, r_ = sid(TWO, [talk("pdA", f"{BTO} | Pydata London 26", pub="2026-08-23T12:00:00Z"),
                   talk("pdB", f"{BTO} [PyCon DE & PyData 2026]", pub="2026-08-23T12:00:00Z")], PV)
i2, r2 = sid([dict(ses(f"{BTO} | Pydata London 26", ["Ines Montani"], "2026-07-24"), event="Yerevan")],
             [talk("pdC", f"{BTO} | Pydata London 26", pub="2026-08-23T12:00:00Z")], PV)
check("pydata: the tag binds the raw title too: another event's session with the tagged title rejects (review F2, round 2)", i2 == [], show(r2))
check("pydata: two tagged recordings of one title each pair with their own event",
      [m["session"]["date"] for m in sorted(r_["matched"], key=lambda m: m["talk"]["id"])] == ["2026-06-06", "2026-04-15"], show(r_))
check("pydata: the adapter names the London and PyCon DE pages' events",
      set(A.ADAPTERS["pydata"]["events"].values()) == {A.PYDATA_LONDON, A.PYDATA_PYCONDE}
      and set(A.ADAPTERS["pydata"]["events"]) <= {u for u, *_ in A.ADAPTERS["pydata"]["sources"]})
i_, r_ = sid([ses(BTO, ["Ines Montani"], "2026-07-24"), ses(BTO, ["Ines Montani"], "2026-06-06")],
             [talk("pd8", BTO, pub="2026-08-23T12:00:00Z")], PV)
check("pydata: one title in two editions' agendas stays ambiguous (never guessed)", i_ == [] and dict(why_t(r_)).get("pd8") == "ambiguous", show(r_))

AIS = A.parse_aie_sessions((FIX / "aie-2026-sessions.json").read_text(encoding="utf-8"))
AIC = A.parse_aie_companies((FIX / "aie-2026-speakers.json").read_text(encoding="utf-8"))
AI_ = A.with_companies(AIS, AIC)
AIT = {s["title"]: s for s in AI_}
check("aie: 'Day 1 —' is the first day of 'June 29 - July 2, 2026', 'Day 4 —' the fourth",
      AIT.get("The Highest Loop", {}).get("date") == "2026-06-30"
      and AIT.get("Computer Use at the Edge of the Statistical Precipice", {}).get("date") == "2026-07-01",
      [(s["title"], s["date"]) for s in AI_])
EU = json.dumps({"dates": "April 8-10, 2026", "sessions": [{"title": "A", "day": "April 9", "speakers": ["X Y"]},
                                                           {"title": "B", "day": "Nov 10", "speakers": ["X Y"]},
                                                           {"title": "C", "date": "2026-11-11", "day": "Nov 11", "speakers": ["X Y"]},
                                                           {"title": "D", "day": "TBA", "speakers": ["X Y"]}]})
check("aie: 'April 9' and 'Nov 10' take the event's year, an ISO `date` wins, an unreadable day stays empty",
      [s["date"] for s in A.parse_aie_sessions(EU)] == ["2026-04-09", "2026-11-10", "2026-11-11", ""],
      A.parse_aie_sessions(EU))
check("aie: speakers.json gives each session its speakers' companies",
      "Programma Labs" in AIT.get("Computer Use at the Edge of the Statistical Precipice", {}).get("companies", []))
CU = "Computer Use at the Edge of the Statistical Precipice"
cases = [("ai1", f"{CU} — Pierluca D'Oro, Programma Labs", [("ai1", ("Pierluca D'Oro",))], "name and company of the session"),
         ("ai2", "The Highest Loop — swyx", [("ai2", ("swyx",))], "the speaker alone"),
         ("ai3", "Where RL Will Take Search – Maximilian-David Rumpf, SID.ai", [("ai3", ("Maximilian-David Rumpf", "Lotte Seifert"))],
          "one of two speakers, en dash"),
         ("ai4", f"{CU} — Pierluca D'Oro, Acme", [], "another company rejects"),
         ("ai5", f"{CU} — John Roe", [], "another person rejects"),
         ("ai6", f"{CU} — Programma Labs", [], "a company alone (no speaker) rejects"),
         ("ai8", f"{CU} — Pierluca D'Oro [Acme]", [], "a bracketed part rejects, never dropped (review F4)")]
for vid, title, want, what in cases:
    i_, r_ = sid(AI_, [talk(vid, title, pub="2026-08-14T12:00:00Z")], A.aie_variants)
    check(f"aie byline: {what}", i_ == want, show(r_))
i_, r_ = sid(AIS, [talk("ai7", f"{CU} — Pierluca D'Oro, Programma Labs", pub="2026-08-14T12:00:00Z")], A.aie_variants)
check("aie byline: without speakers.json the company is not vouched for", i_ == [], show(r_))
PB = A.with_companies([ses("Design for Agents", ["Paul Bakaus"], "2026-06-30"), ses("Ship It", ["Michael Richman"], "2026-06-30")],
                      {"Paul Bakaus": "Renaissance Geek, Inc.", "Michael Richman": "Cmd+Ctrl"})
i_, r_ = sid(PB, [talk("ai9", "Design for Agents — Paul Bakaus, Renaissance Geek, Inc.", pub="2026-08-14T12:00:00Z"),
                  talk("aiA", "Ship It — Michael Richman, Cmd+Ctrl", pub="2026-08-14T12:00:00Z"),
                  talk("aiB", "Ship It — Michael Richman, Cmd+Alt", pub="2026-08-14T12:00:00Z"),
                  talk("aiC", "Ship It — Michael Richman, Ctrl", pub="2026-08-14T12:00:00Z")], A.aie_variants)
check("aie byline: a company with a comma or a plus passes whole; another company or a fragment ('Ctrl') rejects (review F3, N1)",
      [j for j, _ in i_] == ["ai9", "aiA"], show(r_))
i_, r_ = sid(PB, [talk("aiD", "Ship It — Michael Richman, cmd+ctrl", pub="2026-08-14T12:00:00Z"),
                  talk("aiE", "Design for Agents — Paul Bakaus, renaissance geek, inc.", pub="2026-08-14T12:00:00Z"),
                  talk("aiF", "Ship It — Michael Richman, ctrl", pub="2026-08-14T12:00:00Z")], A.aie_variants)
check("aie byline: a whole company in another case passes; its fragment still rejects (S5 discussion 2, F5)",
      sorted(j for j, _ in i_) == ["aiD", "aiE"], show(r_))
MW = A.with_companies([ses("Ship It", ["Alex Roe"], "2026-06-30")], {"Alex Roe": "Maß+Werk"})
i_, r_ = sid(MW, [talk("aiG", "Ship It — Alex Roe, MASS+WERK", pub="2026-08-14T12:00:00Z"),
                  talk("aiH", "Ship It — Alex Roe, Werk", pub="2026-08-14T12:00:00Z")], A.aie_variants)
check("aie byline: a whole company whose case folding changes its length ('Maß' / 'MASS') passes; a fragment rejects (S5 discussion 2, F5 round 2)",
      [j for j, _ in i_] == ["aiG"], show(r_))
AD = A.ADAPTERS["ai-engineer"]
check("aie: every sessions page of the adapter has its speakers page for the companies",
      set(AD["companies"]) == {u for u, *_ in AD["sources"]} and AD["parse"] is A.parse_aie_sessions)
check("every adapter is for the 2026 edition",{a["year"] for a in A.ADAPTERS.values() if isinstance(a.get("year"), int)} == {2026})

print(f"\n{len(FAILS)} failed" if FAILS else "\nall agenda checks passed")
sys.exit(1 if FAILS else 0)
