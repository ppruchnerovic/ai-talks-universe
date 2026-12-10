#!/usr/bin/env python3
"""Speakers from a conference's own agenda, written as a seed.

YouTube rarely says who gave a talk: 38% of the 2026 corpus had no speaker
when this was written, and the title heuristics in sync_catalog.py cannot
find a name the uploader never typed. The conference's programme can. This
module reads an agenda, matches its sessions onto the talks already in the
corpus and writes the stated speakers into `data/seeds/<conference>-<year>.json`,
which sync_catalog.py folds in on every run (a seed's speakers are used
verbatim and skip the name filters).

The one rule everything here serves: **never guess a match.** `speakers` is
weighted 4x in both rankers, so a wrong name does more harm than a missing
one. A session and a talk match only when their normalised titles are equal;
the date and the speaker are used to break a tie or to reject a pair, never
to accept one; whatever is ambiguous or merely close goes into the unmatched
report and not into the seed. Only one edition's year takes part at a time.
A rerun adds entries to the seed or replaces them and never drops one, because
a talk that leaves a seed leaves the catalogue with it.

    cd tools
    python3 agenda.py the-ai-conference --dry-run     # report only
    python3 agenda.py the-ai-conference               # write the seed
    python3 sync_catalog.py && python3 build_index.py

Agenda pages are cached under ~/.cache/ai-talks-universe/<conference>/ and
re-read from there; `--refresh` fetches again (honest User-Agent, at least one
second between requests). Matching, the seed and the report are offline and
deterministic. Tests: `python3 test_agenda.py` (fixtures, no network).
"""

import argparse
import collections
import datetime as dt
import html
import json
import pathlib
import re
import sys
import time
import unicodedata
import urllib.request

import atu

UA = "ai-talks-universe/1.0 (+https://github.com/ppruchnerovic/ai-talks-universe)"
CACHE = pathlib.Path.home() / ".cache" / "ai-talks-universe"
SEEDS = atu.DATA / "seeds"
PACE = 1.0                       # seconds between two requests to an agenda host

# Written before a name, never part of it: "Dr. Jane Doe" is Jane Doe.
HONORIFICS = {"dr", "prof", "mr", "mrs", "ms"}
YT_TITLE_MAX = 100               # YouTube cuts a title at this many characters
YT_CUT_MIN = 95                  # a title this long may have lost its end to that cut
START_MIN = 30                   # the shortest normalised rest the start rule accepts
# What joins the people a title prefix names: "A & B", "A, B and C", "A + B".
PEOPLE_SPLIT_RE = re.compile(r"\s*(?:&|,|\+|\band\b)\s*", re.I)


# --- matching ----------------------------------------------------------------

def normalise_title(text: str | None) -> str:
    """The form two titles must share to be the same title.

    Case, punctuation, quote style, dashes and spacing are the uploader's
    typing and are folded away. Words are the title: none is dropped, so a
    shortened subtitle is a different title and stays unmatched.
    """
    t = unicodedata.normalize("NFKC", text or "").casefold().replace("&", " and ")
    return " ".join(re.findall(r"[^\W_]+", t))


def _person(name: str) -> tuple[str, ...]:
    return tuple(w for w in normalise_title(name).split() if w not in HONORIFICS)


def _prefix_names(prefix: str, speakers: list[str]) -> bool:
    """True when everybody the prefix names is one of the session's speakers.

    A person is the same person when the whole name is equal, honorific aside,
    or when the prefix gives a surname alone ("Dr. Roe" for John Roe). A shared
    first name is somebody else, and so is a co-speaker or a company the agenda
    does not list: "Jane Doe, Acme" is not vouched for by an agenda that says
    "Jane Doe".
    """
    known = [k for k in (_person(s) for s in speakers) if k]
    people = [p for p in (_person(x) for x in PEOPLE_SPLIT_RE.split(prefix)) if p]

    def is_speaker(p: tuple[str, ...]) -> bool:
        return any(p == k or (len(p) == 1 and len(k) > 1 and p[0] == k[-1]) for k in known)

    return bool(people) and all(is_speaker(p) for p in people)


def _names_speaker(talk: dict, session: dict) -> bool:
    title = f" {normalise_title(talk.get('title'))} "
    return any(n and f" {n} " in title
               for n in (normalise_title(s) for s in session["speakers"]))


COMPANY_GENERIC = {"ai", "lab", "labs", "inc", "research", "the", "and", "co"}


def _same_company(a: str, b: str) -> bool:
    """Two spellings of one company: equal, or one is the start or the end of
    the other ("Microsoft" / "Microsoft AI", "DeepMind" / "Google DeepMind").
    The shorter form must hold a word that is not generic ("AI", "Labs")."""
    x, y = normalise_title(a).split(), normalise_title(b).split()
    if not x or not y:
        return False
    short, long_ = sorted((x, y), key=len)
    if not set(short) - COMPANY_GENERIC:
        return False
    return long_[:len(short)] == short or long_[-len(short):] == short


def _names_company(company: str, session: dict) -> bool:
    """True when the stripped suffix is the company of one of the session's speakers.

    The agenda writes "Google DeepMind / Gemma" for one company under two
    names, so each side of a "/" counts. A session that lists no company
    vouches for none.
    """
    names = [n for k in session.get("companies") or [] if k for n in k.split("/") if n.strip()]
    return any(_same_company(company, n) for n in names)


def _start_hits(talk: dict, rest: str, prefix: str | None, sessions: list[dict],
                by_title: dict[str, list[int]]) -> list[int]:
    """Sessions whose agenda title starts with the rest of a cut upload title.

    The D3 exception (the maintainer's answer of 2026-12-09, for titles
    YouTube cut at 100 characters): the upload title is 95 to 100 characters
    long, a speaker prefix was removed and names only the session's speakers,
    and the rest, normalised, is at least START_MIN characters and the start
    of the normalised agenda title. Date and the agenda's `video_id` reject as
    for an exact title. The caller counts it only when this returns exactly
    one session and no other talk is a candidate for that session.
    """
    full = " ".join((talk.get("title") or "").split())
    key = normalise_title(rest)
    if prefix is None or not YT_CUT_MIN <= len(full) <= YT_TITLE_MAX or len(key) < START_MIN:
        return []
    published = (talk.get("published_at") or "")[:10]
    hits = []
    for agenda_title, idx in by_title.items():
        if not agenda_title.startswith(key):
            continue
        for i in idx:
            s = sessions[i]
            if published and published < s["date"][:10]:
                continue
            if s.get("edition") and talk.get("edition") != s["edition"]:
                continue
            if s.get("video_id") and s["video_id"] != talk.get("id"):
                continue
            if _prefix_names(prefix, s["speakers"]):
                hits.append(i)
    return sorted(hits)


def _cut_person(name: str) -> tuple[str, ...]:
    """A name as its whitespace-separated words, each normalised, a hyphenated
    word kept as one ("Jan-Philip" is one given name, not "Jan" and "Philip")."""
    words = ("-".join(normalise_title(w).split()) for w in (name or "").split())
    return tuple(w for w in words if w and w not in HONORIFICS)


def _cut_name_fits(part: tuple[str, ...], speaker: tuple[str, ...], last_cut: bool) -> bool:
    """One name after "..." against one speaker (both from _cut_person): the
    full name, or "First L" (the first name equal, the surname starting with
    the initial). A name the title limit cut off (`last_cut`, one word)
    counts only as the start of the speaker's first name ("Leona" for
    Leonardo)."""
    if not part or not speaker:
        return False
    if part == speaker:
        return True
    if (len(part) == 2 and len(part[1]) == 1 and len(speaker) >= 2
            and part[0] == speaker[0] and speaker[-1].startswith(part[1])):
        return True
    return last_cut and len(part) == 1 and speaker[0].startswith(part[0])


def _cut_names(names: str, speakers: list[str], title_len: int) -> bool:
    """True when every name after "..." is one of the session's speakers, each
    a different one (see _cut_name_fits). Only the last name of a title of
    YT_CUT_MIN characters or more may be cut short. Nothing after "..." is
    dropped: unlike an agenda's own byline, a bracketed note is read as names
    and so rejects the pair."""
    parts = [p for p in (_cut_person(x) for x in SCHED_PARTS_RE.split(names or "")) if p]
    known = [k for k in (_cut_person(s) for s in speakers) if k]
    if not parts or len(parts) > len(known):
        return False
    fits = [{n for n, k in enumerate(known)
             if _cut_name_fits(p, k, i == len(parts) - 1 and title_len >= YT_CUT_MIN)}
            for i, p in enumerate(parts)]

    def assign(i: int, used: frozenset) -> bool:
        return i == len(fits) or any(assign(i + 1, used | {n}) for n in fits[i] - used)

    return assign(0, frozenset())


def _cut_hits(talk: dict, head: str, names: str | None, sessions: list[dict],
              by_title: dict[str, list[int]]) -> list[int]:
    """Sessions whose bare agenda title starts with the head of an upload
    "Head... Names" (the second D3 exception, the maintainer's answer of
    2026-12-09 for the Sched conferences).

    The normalised head is at least START_MIN characters and the start of the
    session's bare agenda title; every name after "..." is one of that
    session's speakers, each a different one (_cut_names); date, edition and
    the agenda's `video_id` reject as for an exact title, and an upload
    without a `published_at` never qualifies. The names only
    reject, the head makes the pair. The caller counts it only when this
    returns exactly one session and no other talk is a candidate for it.
    """
    key = normalise_title(head)
    published = (talk.get("published_at") or "")[:10]
    if not names or len(key) < START_MIN or not published:
        return []                             # an upload without a date proves no order
    full = " ".join((talk.get("title") or "").split())
    hits = []
    for agenda_title, idx in by_title.items():
        if not agenda_title.startswith(key):
            continue
        for i in idx:
            s = sessions[i]
            if published < s["date"][:10]:
                continue
            if s.get("edition") and talk.get("edition") != s["edition"]:
                continue
            if s.get("video_id") and s["video_id"] != talk.get("id"):
                continue
            if _cut_names(names, s["speakers"], len(full)):
                hits.append(i)
    return sorted(hits)


def match_sessions(sessions: list[dict], talks: list[dict], year: int = 2026,
                   variants=None) -> dict:
    """Match agenda sessions onto talks of one year by exact normalised title.

    `variants(title)` lets an adapter undo the uploader's decoration: it
    returns `(candidate_title, prefix)` tuples, where `prefix` is the removed
    text when that text claims to name the speaker, else None. A candidate with
    a prefix counts only if everybody the prefix names is one of the session's
    speakers, so stripping can reject a pair but never invent one. A third
    element, `company`, is a removed suffix that claims to name the speaker's
    company: it counts only if it is one of the session's `companies`, or if
    the agenda itself links this very recording (`video_id`).

    A session that carries a `video_id` (the agenda links its recording) pairs
    with that video only: the id can reject a pair, never make one, so the
    title stays the key (D3 of the plan).
    """
    s_reason: dict[int, str] = {}
    by_title: dict[str, list[int]] = collections.defaultdict(list)
    for i, s in enumerate(sessions):
        if str(s.get("date") or "")[:4] != str(year):
            s_reason[i] = "wrong-year"
        elif not s.get("speakers"):
            s_reason[i] = "no-speakers"
        else:
            by_title[normalise_title(s.get("title"))].append(i)

    pool = [j for j, t in enumerate(talks) if t.get("year") == year]
    pairs: set[tuple[int, int]] = set()
    conflict: set[int] = set()
    starts: dict[int, set[int]] = collections.defaultdict(set)   # talk -> sessions by the start rule
    for j in pool:
        t = talks[j]
        title = t.get("title") or ""
        candidates = [(title, None)] + list(variants(title) if variants else [])
        # An event a variant read from the title binds every candidate, the raw title included.
        tagged = next((c[4] for c in candidates if len(c) > 4 and c[4]), None)
        published = (t.get("published_at") or "")[:10]
        for candidate, prefix, *rest in candidates:
            company = rest[0] if rest else None
            kind = rest[1] if len(rest) > 1 else None
            event = (rest[2] if len(rest) > 2 else None) or tagged   # the upload names its event: only that page's sessions
            if kind == "start":
                starts[j].update(_start_hits(t, candidate, prefix, sessions, by_title))
                continue
            if kind == "cut":
                starts[j].update(_cut_hits(t, candidate, prefix, sessions, by_title))
                continue
            for i in by_title.get(normalise_title(candidate), ()):
                s = sessions[i]
                if published and published < s["date"][:10]:
                    continue                  # uploaded before the session was given
                if s.get("edition") and t.get("edition") != s["edition"]:
                    continue                  # another event's recording
                if event and s.get("event") != event:
                    continue                  # the upload's own tag names another event
                if s.get("video_id") and s["video_id"] != t.get("id"):
                    conflict.add(j)           # the agenda names another recording
                    continue
                if kind == "byline":
                    if not _byline_names(prefix, s):
                        conflict.add(j)       # right title, a byline the agenda does not vouch for
                        continue
                elif prefix is not None and not _prefix_names(prefix, s["speakers"]):
                    conflict.add(j)           # right title, somebody else's name
                    continue
                if company is not None and s.get("video_id") != t.get("id") and not _names_company(company, s):
                    conflict.add(j)           # right title, somebody else's company
                    continue
                pairs.add((j, i))

    # The start rule counts only for a talk with exactly one qualifying session
    # and a session nobody else is a candidate for: not another talk by exact
    # title, not another cut title, counted before any of them is discarded as
    # ambiguous (a cut upload that fits two sessions still competes for both).
    per_session = collections.Counter(i for hits in starts.values() for i in hits)
    start_won: set[tuple[int, int]] = set()
    start_tied: set[int] = set()              # talks the start rule could not decide
    start_amb: set[int] = set()               # sessions such a talk was found for
    for j, hits in starts.items():
        if not hits:
            continue
        i = min(hits)
        if len(hits) == 1 and per_session[i] == 1 and not any(i == i2 and j != j2 for j2, i2 in pairs):
            start_won.add((j, i))
        else:
            start_tied.add(j)
            start_amb.update(hits)
            conflict.discard(j)
    pairs |= start_won
    start_tied -= {j for j, _ in pairs}

    def unique(ps: set[tuple[int, int]]) -> set[tuple[int, int]]:
        n_talk = collections.Counter(j for j, _ in ps)
        n_sess = collections.Counter(i for _, i in ps)
        return {(j, i) for j, i in ps if n_talk[j] == 1 and n_sess[i] == 1}

    won = unique(pairs)
    tied = pairs - won
    # A tie may be broken by the speaker the talk's own title names; nothing
    # else. What is still tied after that is nobody's.
    taken_t = {j for j, _ in won}
    taken_s = {i for _, i in won}
    # A pair of the start rule is never decided by the tie-breaker.
    named = {(j, i) for j, i in tied - start_won if _names_speaker(talks[j], sessions[i])}
    won |= {(j, i) for j, i in unique(named) if j not in taken_t and i not in taken_s}

    matched_t = {j for j, _ in won}
    matched_s = {i for _, i in won}
    in_pair_t = {j for j, _ in pairs}
    in_pair_s = {i for _, i in pairs}
    for i in {i for v in by_title.values() for i in v} - matched_s:
        s_reason[i] = "ambiguous" if i in in_pair_s or i in start_amb else "no-talk"
    t_reason = {}
    for j in pool:
        if j in matched_t:
            continue
        t_reason[j] = ("ambiguous" if j in in_pair_t or j in start_tied
                       else "speaker-conflict" if j in conflict else "no-session")
    return {
        "matched": sorted(({"talk": talks[j], "session": sessions[i]} for j, i in won),
                          key=lambda m: m["talk"]["id"]),
        "unmatched_sessions": [{"session": sessions[i], "reason": s_reason[i]}
                               for i in sorted(s_reason)],
        "unmatched_talks": [{"talk": talks[j], "reason": t_reason[j]}
                            for j in sorted(t_reason)],
    }


# --- the seed ------------------------------------------------------------------

def _why_withheld(m: dict, catalog_videos: dict) -> str | None:
    rec = catalog_videos.get(m["talk"]["id"])
    if not rec:
        return "not-in-catalog"
    if not rec.get("details_at"):
        return "not-enriched"
    stated = {_person(s) for s in m["session"].get("speakers") or []}
    if not stated:
        return "no-speakers"
    if any(_person(s) not in stated for s in m["talk"].get("speakers") or [] if _person(s)):
        return "would-remove-speakers"
    return None


def withheld(matched: list[dict], catalog_videos: dict) -> list[dict]:
    """The matches seed_videos() leaves out, each with its reason, in input order.

    `not-in-catalog`; `not-enriched` (the seed would stamp `details_at` and
    enrich.py would then never fetch the description); `would-remove-speakers`
    (the talk already has a speaker the agenda does not name, and a seed
    replaces the list: a person decides that one, not this tool).
    """
    out = []
    for m in matched:
        reason = _why_withheld(m, catalog_videos)
        if reason:
            out.append({"talk": m["talk"], "session": m["session"], "reason": reason})
    return out


def withheld_report(items: list[dict]) -> str:
    """Markdown for the matches that were found and deliberately not seeded."""
    if not items:
        return ""
    lines = [f"**Matched but not seeded ({len(items)})**", ""]
    for w in items:
        line = f"- `{w['reason']}` {w['talk']['title']} (`{w['talk']['id']}`)"
        if w["reason"] == "would-remove-speakers":
            line += (f": has {', '.join(w['talk'].get('speakers') or [])}; "
                     f"the agenda says {', '.join(w['session']['speakers'])}")
        lines.append(line)
    return "\n".join(lines) + "\n"


def seed_videos(matched: list[dict], catalog_videos: dict, source: str | None = None) -> list[dict]:
    """Seed entries for the matches: the agenda's speakers and nothing else new.

    Title, duration and label are copied from the catalogue so that the fold in
    sync_catalog.py changes one thing about the talk, its speakers. It may add
    names and never drops one: see withheld() for what is left out and why.
    A session read from another page than the seed's `source` (an adapter with
    several pages) names that page as `session_page`, so each speaker list can
    be traced to the page that states it.
    """
    out = []
    for m in matched:
        vid = m["talk"]["id"]
        rec = catalog_videos.get(vid)
        if _why_withheld(m, catalog_videos):
            continue
        out.append({
            "video_id": vid,
            "title": rec.get("title"),
            "duration_s": rec.get("duration_s"),
            "label": rec.get("label"),
            "speakers": list(m["session"]["speakers"]),
            "session_title": m["session"]["title"],
        })
        page = m["session"].get("page")
        if page and page != source:
            out[-1]["session_page"] = page
    return sorted(out, key=lambda v: v["video_id"])


def carry_forward(videos: list[dict], previous: dict | None, result: dict,
                  catalog_videos: dict) -> tuple[list[dict], list[dict]]:
    """The new entries plus every entry of the previous seed they do not replace.

    sync_catalog.merge_source deletes each catalogue video of a seed that the
    seed no longer lists, so an entry falling out of the seed on a rerun would
    delete the talk, speakers included. A rerun therefore only adds entries or
    replaces them: a previous entry whose talk is now withheld, no longer
    matches or has left the year's talks is kept exactly as it was, and
    returned a second time in `kept` as {entry, reason} for the report. Taking
    an entry out is a person's edit of the seed file, never a side effect.
    """
    have = {v["video_id"] for v in videos}
    why = {u["talk"]["id"]: u["reason"] for u in result.get("unmatched_talks", [])}
    why.update((w["talk"]["id"], w["reason"]) for w in withheld(result.get("matched", []), catalog_videos))
    kept = [{"entry": e, "reason": why.get(e["video_id"], "not-in-corpus")}
            for e in (previous or {}).get("videos", [])
            if e.get("video_id") and e["video_id"] not in have]
    kept.sort(key=lambda k: k["entry"]["video_id"])
    return sorted(videos + [k["entry"] for k in kept], key=lambda v: v["video_id"]), kept


def kept_report(kept: list[dict]) -> str:
    """Markdown for the entries a rerun carried over from the previous seed."""
    if not kept:
        return ""
    lines = [f"**Kept from the previous seed ({len(kept)})**", ""]
    lines += [f"- `{k['reason']}` {k['entry'].get('title')} (`{k['entry']['video_id']}`)" for k in kept]
    return "\n".join(lines) + "\n"


def build_seed(conference: str, label: str | None, year: int, source: str,
               channel: str | None, videos: list[dict], previous: dict | None = None) -> dict:
    """The seed file body. `generated_at` moves only when something else did."""
    body = {"conference": conference, "channel": channel, "label": label, "year": year,
            "source": source, "count": len(videos), "videos": videos}
    stamp = None
    if previous and {k: v for k, v in previous.items() if k != "generated_at"} == body:
        stamp = previous.get("generated_at")
    stamp = stamp or dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    return {"conference": conference, "channel": channel, "label": label, "year": year,
            "source": source, "generated_at": stamp, "count": len(videos), "videos": videos}


def unmatched_report(conference: str, result: dict) -> str:
    """Markdown for the PR body: the counts, then everything left unmatched."""
    us, ut = result["unmatched_sessions"], result["unmatched_talks"]
    lines = [f"### Agenda match: `{conference}`", "",
             f"{len(result['matched'])} matched · {len(us)} unmatched sessions · "
             f"{len(ut)} unmatched talks", ""]
    lines += [f"**Sessions without a talk ({len(us)})**", ""]
    lines += [f"- `{u['reason']}` {u['session']['title']}"
              + (f" — {', '.join(u['session']['speakers'])}" if u["session"].get("speakers") else "")
              for u in us] or ["- none"]
    lines += ["", f"**Talks without a session ({len(ut)})**", ""]
    lines += [f"- `{u['reason']}` {u['talk']['title']} (`{u['talk']['id']}`)" for u in ut] or ["- none"]
    return "\n".join(lines) + "\n"


# --- adapters ------------------------------------------------------------------

def _text(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


AICONF_DAY_RE = re.compile(r'<section class="agenda-day" id="agenda-day-(\d{4}-\d\d-\d\d)"')
AICONF_CARD_RE = re.compile(r'<button class="session-card".*?</button>', re.S)
AICONF_TITLE_RE = re.compile(r'<strong class="session-title">(.*?)</strong>', re.S)
AICONF_SPEAKERS_RE = re.compile(r'<span class="speaker-line">(.*?)</span>', re.S)
AICONF_NOBODY = "conference session"      # the speaker line of breaks and mixers


def parse_aiconference(page: str) -> list[dict]:
    """Sessions of agenda.aiconference.com, in page order.

    The app renders every day server-side: one `section.agenda-day` per date,
    one `button.session-card` per session, the names on one line joined by
    " · ". There is no JSON behind it.
    """
    out = []
    parts = AICONF_DAY_RE.split(page)
    for day, chunk in zip(parts[1::2], parts[2::2]):
        for card in AICONF_CARD_RE.findall(chunk):
            title = AICONF_TITLE_RE.search(card)
            if not title:
                continue
            line = AICONF_SPEAKERS_RE.search(card)
            names = [_text(n) for n in re.split(r"\s+·\s+", html.unescape(line.group(1)))] if line else []
            names = [n for n in names if n and n.casefold() != AICONF_NOBODY]
            out.append({"title": _text(title.group(1)), "speakers": names, "date": day})
    return out


AICONF_KEYNOTE_RE = re.compile(r"^(.+?)\s*\|\s*Keynote:\s*(.+)$")
AICONF_YEAR = 2026
# Only this edition's own suffix is decoration. "… | The AI Conference 2025" is
# the uploader saying the recording is another edition's, and stays as it is.
AICONF_SUFFIX_RE = re.compile(rf"^(.+?)\s*\|\s*(?:Panel|The AI Conference {AICONF_YEAR})\s*$")
AICONF_BYLINE_RE = re.compile(r"^([^:|]+?):\s+(.+)$")


def aiconference_variants(title: str) -> list[tuple[str, str | None]]:
    """What the @aiconference channel wraps around an agenda title.

    "Speaker: Title", "Speaker | Keynote: Title", "Title | Panel" and
    "Title | The AI Conference 2026". The speaker prefix is returned so the
    matcher can check it against the agenda.
    """
    title = " ".join((title or "").split())
    out: list[tuple[str, str | None]] = []
    m = AICONF_KEYNOTE_RE.match(title)
    if m:
        out.append((m.group(2), m.group(1)))
    m = AICONF_SUFFIX_RE.match(title)
    if m:
        out.append((m.group(1), None))
    m = AICONF_BYLINE_RE.match(title) if "|" not in title else None
    if m:
        out.append((m.group(2), m.group(1)))
    return out


def parse_sessionize(page: str) -> list[dict]:
    """Sessions of one Sessionize event, from its public `/api/v2/<id>/view/All` JSON.

    Any Sessionize event has this shape: `sessions[]` name their speakers by
    id, `speakers[]` give each id a `fullName`; `startsAt` is local time.
    Service sessions (breaks, registration) are the event's own and skipped.
    """
    data = json.loads(page)
    names = {p["id"]: " ".join((p.get("fullName") or "").split()) for p in data.get("speakers", [])}
    out = []
    for s in data.get("sessions", []):
        if s.get("isServiceSession"):
            continue
        out.append({"title": " ".join((s.get("title") or "").split()),
                    "speakers": [names[i] for i in s.get("speakers") or [] if names.get(i)],
                    "date": (s.get("startsAt") or "")[:10]})
    return out


TESSL_YEAR = 2026


TESSL_EDITION_RE = re.compile(
    r"\s+-\s+(?:(?:AI\s+)?(?:Native\s+)?DevCon(?:\s+London)?(?:\s+June)?(?:\s+(?:2026|'26|26))?|DevCon26)\s*$")
TESSL_BYLINE_RE = re.compile(r"^(.+?)\s+-\s+(.+)$")
TESSL_COLON_RE = re.compile(r"^([^:]+?):\s+(.+)$")
# Every spelling TESSL_EDITION_RE strips, written out, so that a suffix cut
# short by YouTube's 100-character limit can be recognised by its start.
TESSL_SUFFIXES = sorted({f"{ai}{native}DevCon{city}{month}{year}"
                         for ai in ("AI ", "") for native in ("Native ", "")
                         for city in (" London", "") for month in (" June", "")
                         for year in (" 2026", " '26", " 26", "")} | {"DevCon26"})


def _cut_suffix(title: str) -> str | None:
    """The title without an edition suffix that YouTube's limit cut short.

    "… Every Quarter -" and "… AI Adoption - AI N" lose their tails; a tail
    that starts no known suffix ("- Panel Q") is the title's own text.
    """
    if title.endswith(" -"):
        return title[:-2].rstrip()
    head, sep, tail = title.rpartition(" - ")
    if sep and tail and any(s.casefold().startswith(tail.casefold()) for s in TESSL_SUFFIXES):
        return head.rstrip()
    return None


def tessl_variants(title: str) -> list[tuple]:
    """What the @tessl-ai channel wraps around an agenda title.

    "Speaker[s] - Title - AI Native DevCon June 2026" and its spellings ("AI
    DevCon 2026", "DevCon26", "AI DevCon '26", no year). Only a 2026 or a
    yearless edition suffix is stripped, and only together with the speaker
    prefix, which the matcher checks against the session's speakers.

    Three more shapes (the maintainer's answer of 2026-12-09), each only with
    a speaker prefix the matcher checks:
    1. "Speaker[s]: Title", the NYC uploads, with or without a suffix.
    2. A title of 95 to 100 characters, where YouTube's limit cut the
       edition suffix short ("… -", "… - AI N") or off altogether: the byline
       (dash or colon) is stripped from what is left. The year of a cut
       suffix cannot be read; the matcher only pairs 2026 talks with 2026
       sessions.
    3. Such a title with no cut suffix left as a `"start"` candidate (fourth
       element), dash or colon byline: its rest may match the start of an
       agenda title, under the conditions match_sessions() checks (the D3
       exception). A recognised cut suffix means the talk title is whole, so
       that title is never offered for the start rule.
    The reworded titles of the other uploads ("… Will Change Your Mind") are
    not undone: what was cut cannot be told from what was said.
    """
    title = " ".join((title or "").split())
    out: list[tuple] = []

    def add(v: tuple) -> None:
        if v not in out:
            out.append(v)

    m = TESSL_EDITION_RE.search(title)
    base = title[:m.start()] if m else title
    if m:
        b = TESSL_BYLINE_RE.match(base)
        if b:
            add((b.group(2), b.group(1)))
    c = TESSL_COLON_RE.match(base)
    if c:
        add((c.group(2), c.group(1)))
    if not m and YT_CUT_MIN <= len(title) <= YT_TITLE_MAX:
        cut = _cut_suffix(title)
        for rest in ([cut] if cut else []) + [title]:
            for b in _bylines(rest):
                add((b.group(2), b.group(1)))
        # What is left of a cut suffix (" -", " - AI N") shows that the talk
        # title ended right before it: that title is whole, so it is matched
        # exactly and never by its start.
        if not cut:
            for b in _bylines(title):
                add((b.group(2), b.group(1), None, "start"))
    return out


def _bylines(title: str) -> list[re.Match]:
    """The "Speaker[s] - Title" and "Speaker[s]: Title" readings of one title."""
    return [b for b in (TESSL_BYLINE_RE.match(title), TESSL_COLON_RE.match(title)) if b]


AICOUNCIL_PUSH_RE = re.compile(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', re.S)
AICOUNCIL_EDITION = "2026"


def parse_aicouncil(page: str) -> list[dict]:
    """Talks of aicouncil.com/past-events/<year>, from the page's React payload.

    The Next.js app streams its data in `self.__next_f.push([1, "…"])` chunks;
    joined and unescaped, one element carries `{"talks": [...]}`, each talk
    with its speakers (`name`, `company`) and the YouTube `videoId` of its
    recording. The page gives no day per talk, only `conferenceStartDate`.
    """
    flight = "".join(json.loads(p) for p in AICOUNCIL_PUSH_RE.findall(page))
    key = '{"talks":'
    at = flight.index(key) + len(key)
    while flight[at].isspace():
        at += 1
    talks, _ = json.JSONDecoder().raw_decode(flight, at)
    out = []
    for t in talks:
        if str(t.get("year")) != AICOUNCIL_EDITION:
            continue
        people = [p for p in t.get("speakers") or [] if (p.get("name") or "").strip()]
        vid = t.get("videoId")
        out.append({"title": " ".join((t.get("title") or "").split()),
                    "speakers": [" ".join(p["name"].split()) for p in people],
                    "companies": sorted({" ".join(p["company"].split()) for p in people if p.get("company")}),
                    "date": t.get("conferenceStartDate") or "",
                    "video_id": vid if vid and vid != "$undefined" else None})
    return out


AICOUNCIL_COMPANY_RE = re.compile(r"^(.+?)\s*\|\s*([^|]+?)\s*$")


def aicouncil_variants(title: str) -> list[tuple]:
    """"Title | Company": the suffix is a company and must be one of the
    session's speakers' companies (the agenda's own video id guards it too)."""
    m = AICOUNCIL_COMPANY_RE.match(" ".join((title or "").split()))
    return [(m.group(1), None, m.group(2))] if m else []


VLLM_DAY_RE = re.compile(r"<h3[^>]*>[A-Z][a-z]+day, ([A-Z][a-z]+) (\d{1,2})</h3>")
VLLM_ARTICLE_RE = re.compile(r"<article.*?</article>", re.S)
VLLM_TITLE_RE = re.compile(r'<span class="block text-\[15px\] font-bold[^"]*">(.*?)</span>', re.S)
VLLM_PEOPLE_RE = re.compile(r'<span class="mt-1 block text-sm[^"]*">(.*?)</span></span>(?=<button|<span class="h-8)', re.S)
VLLM_PERSON_RE = re.compile(r"^(.*?)\s*(?:\((.*)\))?$")
RAY_YEAR = 2026
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July",
                                      "August", "September", "October", "November", "December"], 1)}


def parse_vllm_conference(page: str) -> list[dict]:
    """Sessions of the vLLM conference schedule (vllm.ai/events/vllm-conference/<year>).

    Static HTML: after "Conference schedule", one `<h3>Weekday, Month D</h3>`
    per day (no year: the page is one edition's, RAY_YEAR), one `<article>`
    per session with a bold title and "Name (Company), …" below it.
    """
    at = page.find("Conference schedule")
    if at < 0:
        return []
    parts = VLLM_DAY_RE.split(page[at:])
    out = []
    for month, day, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        date = f"{RAY_YEAR}-{MONTHS[month]:02d}-{int(day):02d}"
        for art in VLLM_ARTICLE_RE.findall(body):
            title = VLLM_TITLE_RE.search(art)
            if not title:
                continue
            people = VLLM_PEOPLE_RE.search(art)
            speakers, companies = [], set()
            for part in re.split(r",\s*(?![^()]*\))", _text(people.group(1))) if people else []:
                pm = VLLM_PERSON_RE.match(part.strip())
                if pm and pm.group(1):
                    speakers.append(pm.group(1))
                    if pm.group(2):
                        companies.add(pm.group(2).strip())
            out.append({"title": _text(title.group(1)), "speakers": speakers,
                        "companies": sorted(companies), "date": date})
    return out


RAY_NEXT_RE = re.compile(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.S)
RAY_PLACEHOLDER = "presenting keynote"     # a speaker card with no talk title yet
RAY_FIRST_DAY = f"{RAY_YEAR}-08-24"        # the page gives "August 24–26" and no day per talk


def _rich_text(node) -> str:
    if isinstance(node, dict):
        return node.get("value", "") + "".join(_rich_text(c) for c in node.get("content", []))
    return ""


def parse_raysummit_speakers(page: str) -> list[dict]:
    """Featured speakers of anyscale.com/ray-summit/<year>, each with one talk.

    The Contentful `speaker` entries in `__NEXT_DATA__` give `name`,
    `affiliation` and the talk as rich text. Cards that only say "Presenting
    Keynote" name no talk and are skipped. No day per talk: the first day of
    the summit stands in, which only keeps earlier uploads out.
    """
    m = RAY_NEXT_RE.search(page)
    if not m:
        return []
    out = []
    for sec in json.loads(m.group(1))["props"]["pageProps"].get("sections") or []:
        for sub in (sec.get("fields") or {}).get("subsections") or []:
            for e in (sub.get("fields") or {}).get("subsections") or []:
                if ((e.get("sys") or {}).get("contentType") or {}).get("sys", {}).get("id") != "speaker":
                    continue
                f = e.get("fields") or {}
                title = " ".join(_rich_text(f.get("sessionInfoRaySummit")).split())
                name = " ".join((f.get("name") or "").split())
                if not title or not name or title.casefold() == RAY_PLACEHOLDER:
                    continue
                aff = " ".join((f.get("affiliation") or "").split())
                out.append({"title": title, "speakers": [name], "companies": [aff] if aff else [],
                            "date": RAY_FIRST_DAY})
    return out


RAY_SUFFIX_RE = re.compile(rf"^(.+?)\s*\|\s*([^|]+?)\s*\|\s*Ray Summit {RAY_YEAR}\s*$")
RAY_EDITION_RE = re.compile(rf"^(.+?)\s*\|\s*Ray Summit {RAY_YEAR}\s*$")


def raysummit_variants(title: str) -> list[tuple]:
    """"Title | Company | Ray Summit 2026" and "Title | Ray Summit 2026".

    Only this edition's suffix is decoration; the company must be one of the
    session's speakers' companies.
    """
    title = " ".join((title or "").split())
    m = RAY_SUFFIX_RE.match(title)
    if m:
        return [(m.group(1), None, m.group(2))]
    m = RAY_EDITION_RE.match(title)
    return [(m.group(1), None)] if m else []


SCHED_YEAR = 2026
SCHED_BLOCK_RE = re.compile(r'<div class="sched-container">(.*?)<!-- container -->', re.S)
SCHED_TITLE_RE = re.compile(r'<span class="session-title">(.*?)</span>', re.S)
SCHED_DATE_RE = re.compile(r'<div class="list-single__date">\s*[A-Z][a-z]+day\s+([A-Z][a-z]+)\s+(\d{1,2}),\s+(\d{4})')
SCHED_PERSON_RE = re.compile(r'<div class="sched-person-session">.*?<h2><a [^>]*>(.*?)</a></h2>', re.S)
# What joins the people and companies of a Sched byline: "A & B, Co" and
# "A, B & C, Co1; D, Co2".
SCHED_PARTS_RE = re.compile(r"\s*(?:&|,|;|\+|\band\b)\s*", re.I)
SCHED_BYLINE_RE = re.compile(r"^(.*\S)\s*-\s+(.+)$")     # the last " - ", or "Title- Name"
SCHED_NOTE_RE = re.compile(r"\s*\[[^\]]*\]\s*$")          # "[Pre-Registration Required, …]"
SCHED_CUT_RE = re.compile(r"^(.*\S)\s*(?:\.\.\.|…)\s*(\S.*)$")   # "Head... Names", the last "..."


def _byline_parts(byline: str) -> list[tuple[str, ...]]:
    return [p for p in (_person(x) for x in SCHED_PARTS_RE.split(SCHED_NOTE_RE.sub("", byline))) if p]


def _split_sched_title(raw: str, speakers: list[str]) -> tuple[str, list[str]]:
    """The bare title and the companies of a Sched title "Title - Names, Company".

    Sched appends the session's speakers and their companies to the title.
    The tail after the last " - " is that byline only when it names one of the
    session's speakers; its other parts are the companies the agenda itself
    prints, kept so that an upload's byline can be checked against them. A
    title whose tail names nobody ("Sponsor Activity - Meet AWS") is whole.
    """
    m = SCHED_BYLINE_RE.match(raw)
    if not m or not speakers:
        return raw, []
    known = {_person(s) for s in speakers}
    parts = _byline_parts(m.group(2))
    if not any(_prefix_names(" ".join(p), speakers) for p in parts):
        return raw, []
    companies = [" ".join(p) for p in parts if p not in known and not _prefix_names(" ".join(p), speakers)]
    return m.group(1).strip(), sorted(set(companies))


def parse_sched(page: str) -> list[dict]:
    """Sessions of one Sched event, from its static `/list/descriptions/` page.

    Any Sched site has this shape: one `div.sched-container` per session, the
    title in `span.session-title` with the byline " - Speaker, Company"
    appended, the full date in `div.list-single__date`, each speaker in a
    `.sched-person-session h2 a`. Breaks, registration and sponsor slots list
    nobody and are kept as sessions without speakers (never matched). The
    session's `title` is the bare title; `sched_title` is the page's own.
    """
    out = []
    for block in SCHED_BLOCK_RE.findall(page):
        title = SCHED_TITLE_RE.search(block)
        if not title:
            continue
        raw = _text(title.group(1))
        names = [n for n in (_text(x) for x in SCHED_PERSON_RE.findall(block)) if n]
        d = SCHED_DATE_RE.search(block)
        date = f"{d.group(3)}-{MONTHS[d.group(1)]:02d}-{int(d.group(2)):02d}" if d and d.group(1) in MONTHS else ""
        bare, companies = _split_sched_title(raw, names)
        out.append({"title": bare, "sched_title": raw, "speakers": names,
                    "companies": companies, "date": date})
    return out


def sched_variants(title: str) -> list[tuple]:
    """"Title - Names[, Company]": the Linux Foundation channels upload a Sched
    session under the page's own title, often without the company.

    The byline is a `"byline"` claim (fourth element): every person or company
    it names must be one of the session's speakers or one of the companies
    the agenda prints in its own title, and at least one must be a speaker
    (see _byline_names). A title cut short with "..." before the names
    ("Head... Names", the last "...") offers its head as a `"cut"` claim: it
    may match the start of the agenda title only under _cut_hits (the second
    D3 exception). No "..." or no names after it offers nothing.
    """
    t = " ".join((title or "").split())
    out = []
    m = SCHED_BYLINE_RE.match(t)
    if m:
        out.append((m.group(1), m.group(2), None, "byline"))
    c = SCHED_CUT_RE.match(t)
    if c:
        out.append((c.group(1), c.group(2), None, "cut"))
    return out


def _company_cut(tail: str, company: str) -> int | None:
    """Where `company` starts at the end of `tail`, compared case-folded, when
    a separator ("," "&" ";" "+") precedes it; else None. The cut is found in
    `tail` itself, since folding may change a length ("Maß" -> "mass")."""
    want = company.casefold()
    for i in range(1, len(tail)):
        if tail[i:].casefold() == want:
            return i if tail[:i].rstrip().endswith((",", "&", ";", "+")) else None
    return None


def _byline_names(byline: str, session: dict) -> bool:
    """True when every part of an upload's byline is one of the session's
    speakers or one of the companies its agenda title names, and at least one
    part is a speaker. A part that is neither (another person, another
    company) rejects the pair."""
    speakers = session["speakers"]
    companies = {_person(c) for c in session.get("companies") or []}
    # A company the agenda lists whole ("Renaissance Geek, Inc.", "Cmd+Ctrl")
    # is taken off the byline's end whole, in any case ("cmd+ctrl"), so its
    # own comma or plus never splits it, and a fragment of it ("Ctrl") is no
    # company.
    tail = byline.rstrip()
    for c in sorted((c for c in session.get("companies") or [] if c), key=len, reverse=True):
        cut = _company_cut(tail, c)
        if cut is not None:
            byline = tail[:cut].rstrip().rstrip(",&;+")
            break
    parts = _byline_parts(byline)
    is_speaker = [_prefix_names(" ".join(p), speakers) for p in parts]
    return any(is_speaker) and all(s or p in companies for p, s in zip(parts, is_speaker))


# --- TMLS / MLOps World: the speakers page ------------------------------------------

TMLS_FIRST_DAY = "2026-06-16"              # TMLS 2026, 16-18 June; the cards carry no day
TMLS_EDITION_RE = re.compile(r"<h1[^>]*>\s*Meet\s+2026\s+TMLS\s+Speakers\s*</h1>", re.I)   # the yearless URL's heading
TMLS_CARD_RE = re.compile(r'<a [^>]*href="#elementor-action[^"]*"[^>]*>(.*?)</a>', re.S)
TMLS_NAME_RE = re.compile(r"<h5[^>]*>(.*?)</h5>", re.S)
TMLS_TEXT_RE = re.compile(r'data-widget_type="text-editor\.default">\s*<div[^>]*>(.*?)</div>', re.S)


def parse_tmls_speakers(page: str) -> list[dict]:
    """Sessions of TMLS, from the speaker cards of torontomachinelearning.com/speakers/.

    Each card is a link holding the speaker's name (`h5`) and three text
    blocks: role, company, talk title. Cards with one title are one session;
    its speakers and companies are the cards' names and companies, in page
    order. A card without exactly three blocks is not a speaker card.
    Cards are grouped by the normalised title (two that differ only in case
    are one session, under the first card's title).
    The page gives no day, so every session carries the first day. The URL
    has no year: a page whose `h1` is not "Meet 2026 TMLS Speakers" is
    another edition and yields nothing.
    """
    if not TMLS_EDITION_RE.search(page):
        return []
    by_title: dict[str, dict] = {}
    for card in TMLS_CARD_RE.findall(page):
        name = TMLS_NAME_RE.search(card)
        texts = [_text(x) for x in TMLS_TEXT_RE.findall(card)]
        if not name or len(texts) != 3 or not texts[2]:
            continue
        s = by_title.setdefault(normalise_title(texts[2]), {"title": texts[2], "speakers": [], "companies": [],
                                           "date": TMLS_FIRST_DAY})
        person = _text(name.group(1))
        if person and person not in s["speakers"]:
            s["speakers"].append(person)
        for company in (c.strip() for c in texts[1].split(",")):
            if company and company not in s["companies"]:
                s["companies"].append(company)
    return list(by_title.values())


# --- pretalx (PyData): the schedule export -------------------------------------------

PRETALX_BLOCK_RE = re.compile(r"\s*lightning talks?(?:\s*[#:\-\u2013]?\s*\d+)?\s*", re.I)   # the whole title: "Lightning Talks", "Lightning Talks 2"


def parse_pretalx(page: str) -> list[dict]:
    """Sessions of one pretalx event, from `/<event>/schedule/export/schedule.json`.

    Any pretalx event has this shape: `schedule.conference.days[].rooms` maps
    a room to its talks, each with `title`, `date` (ISO, local time) and
    `persons[].public_name` (older exports: `name`). A lightning-talk block
    (the whole title is "Lightning Talks", maybe numbered) lists its host,
    not the people who speak in it, so it keeps no speakers (never matched);
    a talk whose title merely contains the phrase keeps its speakers.
    """
    conf = json.loads(page)["schedule"]["conference"]
    out = []
    for day in conf.get("days") or []:
        for talks in (day.get("rooms") or {}).values():
            for t in talks:
                people = [" ".join((p.get("public_name") or p.get("name") or "").split())
                          for p in t.get("persons") or []]
                title = " ".join((t.get("title") or "").split())
                out.append({"title": title,
                            "speakers": [] if PRETALX_BLOCK_RE.fullmatch(title) else [p for p in people if p],
                            "date": (t.get("date") or "")[:10]})
    return out


PYDATA_EDITION_RE = re.compile(r"^(.+?)\s*(?:\|\s*(PyData London 26)|\[(PyCon DE & PyData 2026)\])\s*$", re.I)
PYDATA_LONDON = "PyData London 26"
PYDATA_PYCONDE = "PyCon DE & PyData 2026"
PYDATA_KEYNOTE_RE = re.compile(r"^Keynote\s*-\s*(.+)$", re.I)
PYDATA_SPACED_RE = re.compile(r"^(.+?)\s+-\s+(.+)$")     # "Names - Title", the first " - "
PYDATA_TIGHT_RE = re.compile(r"^([^-]+?)\s*-\s*(.+)$")    # "Names-Title" / "Names- Title", the first "-"


def pydata_variants(title: str) -> list[tuple]:
    """The PyData channel's decorations of a 2026 upload.

    The edition tag of this year's London or PyCon DE upload (" | Pydata
    London 26", " [PyCon DE & PyData 2026]") and a leading "Keynote - " are
    dropped with no claim, but the tag restricts the upload to that event's
    sessions (the adapter's `events`). "Names - Title" (also "Names-Title") offers the
    title with the names as a prefix claim: everybody named must be a session
    speaker (surnames alone allowed, see _prefix_names). Both the first
    spaced dash and the first dash are tried, since a name may hold a hyphen
    ("Oriol Abril-Pla - …") and a title may too ("Build-to-own AI").
    """
    t = " ".join((title or "").split())
    out: list[tuple] = []
    event = None
    m = PYDATA_EDITION_RE.match(t)
    if m:
        t = m.group(1)
        event = PYDATA_LONDON if m.group(2) else PYDATA_PYCONDE
        out.append((t, None))
    k = PYDATA_KEYNOTE_RE.match(t)
    if k:
        t = k.group(1)
        out.append((t, None))
    for rx in (PYDATA_SPACED_RE, PYDATA_TIGHT_RE):
        n = rx.match(t)
        if n and (n.group(2), n.group(1)) not in out:
            out.append((n.group(2), n.group(1)))
    # A tagged upload names its event: every candidate carries it (fifth element),
    # so it pairs only with that event's sessions (the adapter's `events`).
    return [(c, pre, None, None, event) for c, pre in out] if event else out


# --- AI Engineer: sessions.json ---------------------------------------------------

AIE_DATES_RE = re.compile(r"^([A-Z][a-z]+)\s+(\d{1,2})\b.*?(\d{4})\s*$")
AIE_DAY_RE = re.compile(r"^([A-Z][a-z]+)\s+(\d{1,2})$")
AIE_DAYN_RE = re.compile(r"^Day (\d+)\b")
AIE_BYLINE_RE = re.compile(r"^(.*\S)\s+[—–]\s+(.+)$")          # "Title — Speaker", the last dash


def _month(name: str) -> int | None:
    return MONTHS.get(name) or next((n for m, n in MONTHS.items() if m.startswith(name) and len(name) >= 3), None)


def parse_aie_sessions(page: str) -> list[dict]:
    """Sessions of one AI Engineer event, from its static `/<event>/<year>/sessions.json`.

    Each session has `title` and `speakers` (names). The day is given three
    ways: `date` (ISO), `day` as "April 8" / "Nov 10", or `day` as "Day 2 —
    …", counted from the first day of the event's `dates` ("June 29 - July 2,
    2026"). A day none of these reads stays empty, which never matches.
    """
    data = json.loads(page)
    first = AIE_DATES_RE.match(data.get("dates") or "")
    year = first.group(3) if first else ""
    start = (dt.date(int(year), _month(first.group(1)), int(first.group(2)))
             if first and _month(first.group(1)) else None)
    out = []
    for s in data.get("sessions") or []:
        day = (s.get("day") or "").strip()
        date = (s.get("date") or "")[:10]
        if not date and (m := AIE_DAY_RE.match(day)) and _month(m.group(1)) and year:
            date = f"{year}-{_month(m.group(1)):02d}-{int(m.group(2)):02d}"
        if not date and (m := AIE_DAYN_RE.match(day)) and start:
            date = (start + dt.timedelta(days=int(m.group(1)) - 1)).isoformat()
        out.append({"title": " ".join((s.get("title") or "").split()),
                    "speakers": [" ".join(n.split()) for n in s.get("speakers") or [] if n and n.strip()],
                    "date": date})
    return out


def parse_aie_companies(page: str) -> dict[str, str]:
    """Speaker name -> company, from an AI Engineer event's `speakers.json`."""
    return {" ".join(p["name"].split()): " ".join((p.get("company") or "").split())
            for p in json.loads(page).get("speakers") or [] if (p.get("name") or "").strip()}


def with_companies(sessions: list[dict], companies: dict[str, str]) -> list[dict]:
    """The sessions with `companies` set from a name -> company map (a page
    that lists them apart from the sessions). A speaker the map lacks adds none."""
    return [dict(s, companies=sorted({companies[n] for n in s["speakers"] if companies.get(n)}))
            for s in sessions]


def aie_variants(title: str) -> list[tuple]:
    """"Title — Speaker[, Company]": the AI Engineer channel appends the
    speaker after an em or en dash. The tail is a byline claim: every part
    must be a session speaker or one of its speakers' companies, and at
    least one a speaker (see _byline_names; `speakers.json` gives the
    companies, attached through the adapter's `companies`)."""
    m = AIE_BYLINE_RE.match(" ".join((title or "").split()))
    if not m or re.search(r"[\[\]]", m.group(2)):
        return []          # a bracketed part would be dropped unchecked by _byline_parts
    return [(m.group(1), m.group(2), None, "byline")]


# One entry per conference; `parse` and `variants` are per platform, so two
# sites on the same platform share them (parse_sessionize reads any Sessionize
# event, parse_sched any Sched event). `sources` lists several pages of one
# conference, e.g. two editions; `editions` ties a page to the playlist label
# (`edition`) of its recordings, so one event's sessions never pair with
# another event's uploads; `companies` names, for a page, the page that gives
# its speakers' companies (url, cache, parse -> {name: company}); `events`
# names a page's event for an upload whose own tag names it (pydata_variants).
ADAPTERS = {
    "the-ai-conference": {
        "year": AICONF_YEAR,
        "url": "https://agenda.aiconference.com/?embedded=1",
        "cache": "agenda-app.html",
        "parse": parse_aiconference,
        "variants": aiconference_variants,
    },
    # Read from Sessionize only: tessl.io's terms forbid automated access (D6).
    "ai-devcon-tessl": {
        "year": TESSL_YEAR,
        "url": "https://sessionize.com/api/v2/dcbso6w5/view/All",
        "sources": [("https://sessionize.com/api/v2/24edz0ti/view/All", "sessionize-24edz0ti.json"),   # London, June
                    ("https://sessionize.com/api/v2/dcbso6w5/view/All", "sessionize-dcbso6w5.json")],  # NYC, November
        "parse": parse_sessionize,
        "variants": tessl_variants,
    },
    "ai-council": {
        "year": int(AICOUNCIL_EDITION),
        "url": "https://www.aicouncil.com/past-events/2026",
        "cache": "past-events-2026.html",
        "parse": parse_aicouncil,
        "variants": aicouncil_variants,
    },
    # No full agenda survives (ai-conferences.md): the vLLM track's schedule
    # and the featured speakers of the summit page.
    "ray-summit": {
        "year": RAY_YEAR,
        "url": "https://www.anyscale.com/ray-summit/2026",
        "sources": [("https://vllm.ai/events/vllm-conference/2026", "vllm-conference-2026.html", parse_vllm_conference),
                    ("https://www.anyscale.com/ray-summit/2026", "ray-summit-2026.html", parse_raysummit_speakers)],
        "variants": raysummit_variants,
    },
    # Sched, the 2026 events whose recordings the corpus holds (ai-conferences.md).
    "kubecon": {
        "year": SCHED_YEAR,
        "url": "https://kccnceu2026.sched.com/list/descriptions/",
        "cache": "sched-kccnceu2026.html",
        "editions": {"https://kccnceu2026.sched.com/list/descriptions/": "KubeCon EU 2026"},
        "parse": parse_sched,
        "variants": sched_variants,
    },
    "lf-ai-dev": {
        "year": SCHED_YEAR,
        "url": "https://osselcna2026.sched.com/list/descriptions/",
        "cache": "sched-osselcna2026.html",
        "editions": {"https://osselcna2026.sched.com/list/descriptions/": "Open Source Summit + ELC NA 2026"},
        "parse": parse_sched,
        "variants": sched_variants,
    },
    "mcp-dev-summit": {
        "year": SCHED_YEAR,
        "url": "https://mcpdevsummitna26.sched.com/list/descriptions/",
        "cache": "sched-mcpdevsummitna26.html",
        "editions": {"https://mcpdevsummitna26.sched.com/list/descriptions/": "MCP Dev Summit NA 2026"},
        "parse": parse_sched,
        "variants": sched_variants,
    },
    # The speaker cards only: the Whova agenda embeds are off limits (D6).
    "mlops-world-tmls": {
        "year": 2026,
        "url": "https://www.torontomachinelearning.com/speakers/",
        "cache": "tmls-speakers.html",
        "parse": parse_tmls_speakers,
        "variants": None,
    },
    # pretalx, one event per PyData edition of 2026 that published a schedule.
    "pydata": {
        "year": 2026,
        "url": "https://pretalx.pycon.am/pydata-pycon-2026/schedule/",
        "sources": [
            ("https://pretalx.pycon.am/pydata-pycon-2026/schedule/export/schedule.json", "pretalx-pydata-pycon-2026.json"),
            ("https://pretalx.com/pydata-london-2026/schedule/export/schedule.json", "pretalx-pydata-london-2026.json"),
            ("https://pretalx.com/pyconde-pydata-2026/schedule/export/schedule.json", "pretalx-pyconde-pydata-2026.json"),
            ("https://pretalx.com/pydata-global-2026/schedule/export/schedule.json", "pretalx-pydata-global-2026.json"),
        ],
        "events": {"https://pretalx.com/pydata-london-2026/schedule/export/schedule.json": PYDATA_LONDON,
                   "https://pretalx.com/pyconde-pydata-2026/schedule/export/schedule.json": PYDATA_PYCONDE},
        "parse": parse_pretalx,
        "variants": pydata_variants,
    },
    # The three 2026 events with a sessions.json (Miami, Singapore, Paris, NYC
    # and Shanghai have HTML schedules only).
    "ai-engineer": {
        "year": 2026,
        "url": "https://ai.engineer/worldsfair/2026/sessions.json",
        "sources": [("https://ai.engineer/europe/2026/sessions.json", "aie-europe-2026.json"),
                    ("https://ai.engineer/worldsfair/2026/sessions.json", "aie-worldsfair-2026.json"),
                    ("https://ai.engineer/code/2026/sessions.json", "aie-code-2026.json")],
        "companies": {f"https://ai.engineer/{e}/2026/sessions.json":
                      (f"https://ai.engineer/{e}/2026/speakers.json", f"aie-{e}-2026-speakers.json", parse_aie_companies)
                      for e in ("europe", "worldsfair", "code")},
        "parse": parse_aie_sessions,
        "variants": aie_variants,
    },
}


# --- running one -----------------------------------------------------------------

def fetch(slug: str, url: str, name: str, refresh: bool = False) -> str:
    """The agenda page, from the cache when it is there."""
    path = CACHE / slug / name
    if path.exists() and not refresh:
        return path.read_text(encoding="utf-8")
    time.sleep(PACE)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode("utf-8", "replace")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return text


def agenda_sources(ad: dict) -> list[tuple]:
    """(url, cache name, parser) for each page of one adapter, in reading order.

    An adapter names one page (`url`, `cache`, `parse`) or several (`sources`
    of `(url, cache)` or `(url, cache, parse)`; `parse` is the default)."""
    pages = ad.get("sources") or [(ad["url"], ad["cache"])]
    return [(p[0], p[1], p[2] if len(p) > 2 else ad["parse"]) for p in pages]


def run(slug: str, refresh: bool = False, dry_run: bool = False) -> tuple[dict, dict, str]:
    """Fetch (or read) the agenda, match, write the seed. Returns (result, seed, report).

    A rerun adds and replaces entries and never drops one: see carry_forward().
    """
    ad = ADAPTERS[slug]
    conf = next(c for c in atu.load_registry()["conferences"] if c["slug"] == slug)
    editions = ad.get("editions") or {}
    events = ad.get("events") or {}
    sessions = []
    for url, name, parse in agenda_sources(ad):
        found = parse(fetch(slug, url, name, refresh))
        if url in (ad.get("companies") or {}):        # the companies live on a page of their own
            c_url, c_name, c_parse = ad["companies"][url]
            found = with_companies(found, c_parse(fetch(slug, c_url, c_name, refresh)))
        sessions += [dict(x, page=url, **({"edition": editions[url]} if url in editions else {}),
                          **({"event": events[url]} if url in events else {})) for x in found]
    talks = [t for t in atu.load_talks() if t["conference"] == slug]
    result = match_sessions(sessions, talks, ad["year"], ad["variants"])
    catalog = atu.load_catalog(slug).get("videos", {})
    path = SEEDS / f"{slug}-{ad['year']}.json"
    previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    videos, kept = carry_forward(seed_videos(result["matched"], catalog, ad["url"]), previous, result, catalog)

    channels = collections.Counter(catalog.get(v["video_id"], {}).get("channel") for v in videos)
    channels.pop(None, None)
    labels = collections.Counter(v["label"] for v in videos if v.get("label"))
    seed = build_seed(slug,
                      labels.most_common(1)[0][0] if labels else conf["name"],
                      ad["year"], ad["url"],
                      channels.most_common(1)[0][0] if channels else None,
                      videos, previous)
    if not dry_run:
        atu.write_json(path, seed)

    report = unmatched_report(slug, result)
    held = withheld_report(withheld(result["matched"], catalog))
    if held:
        report += "\n" + held
    if kept:
        report += "\n" + kept_report(kept)
    return result, seed, report


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("conference", choices=sorted(ADAPTERS))
    ap.add_argument("--refresh", action="store_true", help="fetch the agenda again instead of reading the cache")
    ap.add_argument("--dry-run", action="store_true", help="match and report, write no seed")
    ap.add_argument("--report", metavar="FILE", help="also write the unmatched report here")
    args = ap.parse_args()

    result, seed, report = run(args.conference, args.refresh, args.dry_run)
    print(report)
    if args.report:
        pathlib.Path(args.report).write_text(report, encoding="utf-8")
    where = f"data/seeds/{args.conference}-{seed['year']}.json"
    print(f"{seed['count']} seed entries " + ("(dry run, nothing written)" if args.dry_run else f"→ {where}"),
          file=sys.stderr)


if __name__ == "__main__":
    main()
