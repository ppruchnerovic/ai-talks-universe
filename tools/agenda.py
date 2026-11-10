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


def match_sessions(sessions: list[dict], talks: list[dict], year: int = 2026,
                   variants=None) -> dict:
    """Match agenda sessions onto talks of one year by exact normalised title.

    `variants(title)` lets an adapter undo the uploader's decoration: it
    returns `(candidate_title, prefix)` tuples, where `prefix` is the removed
    text when that text claims to name the speaker, else None. A candidate with
    a prefix counts only if everybody the prefix names is one of the session's
    speakers, so stripping can reject a pair but never invent one.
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
    for j in pool:
        t = talks[j]
        title = t.get("title") or ""
        candidates = [(title, None)] + list(variants(title) if variants else [])
        published = (t.get("published_at") or "")[:10]
        for candidate, prefix in candidates:
            for i in by_title.get(normalise_title(candidate), ()):
                s = sessions[i]
                if published and published < s["date"]:
                    continue                  # uploaded before the session was given
                if prefix is not None and not _prefix_names(prefix, s["speakers"]):
                    conflict.add(j)           # right title, somebody else's name
                    continue
                pairs.add((j, i))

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
    named = {(j, i) for j, i in tied if _names_speaker(talks[j], sessions[i])}
    won |= {(j, i) for j, i in unique(named) if j not in taken_t and i not in taken_s}

    matched_t = {j for j, _ in won}
    matched_s = {i for _, i in won}
    in_pair_t = {j for j, _ in pairs}
    in_pair_s = {i for _, i in pairs}
    for i in {i for v in by_title.values() for i in v} - matched_s:
        s_reason[i] = "ambiguous" if i in in_pair_s else "no-talk"
    t_reason = {}
    for j in pool:
        if j in matched_t:
            continue
        t_reason[j] = ("ambiguous" if j in in_pair_t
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


def seed_videos(matched: list[dict], catalog_videos: dict) -> list[dict]:
    """Seed entries for the matches: the agenda's speakers and nothing else new.

    Title, duration and label are copied from the catalogue so that the fold in
    sync_catalog.py changes one thing about the talk, its speakers. It may add
    names and never drops one: see withheld() for what is left out and why.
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


# One entry per conference; `parse` and `variants` are per platform, so two
# sites on the same platform share them.
ADAPTERS = {
    "the-ai-conference": {
        "year": AICONF_YEAR,
        "url": "https://agenda.aiconference.com/?embedded=1",
        "cache": "agenda-app.html",
        "parse": parse_aiconference,
        "variants": aiconference_variants,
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


def run(slug: str, refresh: bool = False, dry_run: bool = False) -> tuple[dict, dict, str]:
    """Fetch (or read) the agenda, match, write the seed. Returns (result, seed, report).

    A rerun adds and replaces entries and never drops one: see carry_forward().
    """
    ad = ADAPTERS[slug]
    conf = next(c for c in atu.load_registry()["conferences"] if c["slug"] == slug)
    sessions = ad["parse"](fetch(slug, ad["url"], ad["cache"], refresh))
    talks = [t for t in atu.load_talks() if t["conference"] == slug]
    result = match_sessions(sessions, talks, ad["year"], ad["variants"])
    catalog = atu.load_catalog(slug).get("videos", {})
    path = SEEDS / f"{slug}-{ad['year']}.json"
    previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    videos, kept = carry_forward(seed_videos(result["matched"], catalog), previous, result, catalog)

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
