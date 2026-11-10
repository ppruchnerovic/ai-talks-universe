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

# Words a title's speaker prefix may share with a session's speaker without
# that saying anything about who spoke.
NOT_A_NAME_WORD = {"dr", "prof", "mr", "mrs", "ms", "and", "the"}


# --- matching ----------------------------------------------------------------

def normalise_title(text: str | None) -> str:
    """The form two titles must share to be the same title.

    Case, punctuation, quote style, dashes and spacing are the uploader's
    typing and are folded away. Words are the title: none is dropped, so a
    shortened subtitle is a different title and stays unmatched.
    """
    t = unicodedata.normalize("NFKC", text or "").casefold().replace("&", " and ")
    return " ".join(re.findall(r"[^\W_]+", t))


def _name_words(text: str) -> set[str]:
    return {w for w in normalise_title(text).split()
            if len(w) >= 2 and w not in NOT_A_NAME_WORD}


def _prefix_names(prefix: str, speakers: list[str]) -> bool:
    words = _name_words(prefix)
    return any(words & _name_words(s) for s in speakers)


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
    a prefix counts only if the prefix shares a name word with the session's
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

def seed_videos(matched: list[dict], catalog_videos: dict) -> list[dict]:
    """Seed entries for the matches: the agenda's speakers and nothing else new.

    Title, duration and label are copied from the catalogue so that the fold in
    sync_catalog.py changes one thing about the talk, its speakers. A video the
    catalogue has not enriched yet is left out: the seed would stamp
    `details_at` and enrich.py would then never fetch its description.
    """
    out = []
    for m in matched:
        vid = m["talk"]["id"]
        rec = catalog_videos.get(vid)
        if not rec or not rec.get("details_at") or not m["session"].get("speakers"):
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
AICONF_SUFFIX_RE = re.compile(r"^(.+?)\s*\|\s*(?:Panel|The AI Conference \d{4})\s*$")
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
        "year": 2026,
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
    """Fetch (or read) the agenda, match, write the seed. Returns (result, seed, report)."""
    ad = ADAPTERS[slug]
    conf = next(c for c in atu.load_registry()["conferences"] if c["slug"] == slug)
    sessions = ad["parse"](fetch(slug, ad["url"], ad["cache"], refresh))
    talks = [t for t in atu.load_talks() if t["conference"] == slug]
    result = match_sessions(sessions, talks, ad["year"], ad["variants"])
    catalog = atu.load_catalog(slug).get("videos", {})
    videos = seed_videos(result["matched"], catalog)

    channels = collections.Counter(catalog[v["video_id"]].get("channel") for v in videos)
    channels.pop(None, None)
    labels = collections.Counter(v["label"] for v in videos if v.get("label"))
    path = SEEDS / f"{slug}-{ad['year']}.json"
    previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    seed = build_seed(slug,
                      labels.most_common(1)[0][0] if labels else conf["name"],
                      ad["year"], ad["url"],
                      channels.most_common(1)[0][0] if channels else None,
                      videos, previous)
    if not dry_run:
        atu.write_json(path, seed)

    seeded = {v["video_id"] for v in videos}
    had = {t["id"]: t["speakers"] for t in talks}
    report = unmatched_report(slug, result)
    held = [m["talk"] for m in result["matched"] if m["talk"]["id"] not in seeded]
    if held:
        report += f"\n**Matched but not seeded, not enriched yet ({len(held)})**\n\n"
        report += "".join(f"- {t['title']} (`{t['id']}`)\n" for t in held)
    changed = [v for v in videos if had.get(v["video_id"]) and had[v["video_id"]] != v["speakers"]]
    if changed:
        report += f"\n**Guessed speakers replaced by the agenda's ({len(changed)})**\n\n"
        report += "".join(f"- {v['title']}: {', '.join(had[v['video_id']])} → "
                          f"{', '.join(v['speakers'])}\n" for v in changed)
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
