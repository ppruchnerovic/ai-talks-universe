#!/usr/bin/env python3
"""Compare the corpus in the working tree against the one committed, and say
whether a refresh improved it or hollowed it out.

Written after a scheduled `kb-refresh` run committed straight to `main` and
wrote `channel: null` over ~4,540 talks. Enumeration from a GitHub runner is
throttled by YouTube, and the throttling does not fail the run — it returns
videos with titles and durations and no uploader, which `sync_catalog.py` then
writes over good data.

Neither existing backstop caught it, because both count videos: a source that
comes back empty keeps its cached videos, and the corpus refuses to shrink more
than 10% without `--allow-shrink`. That run returned a plausible *number* of
videos with a field hollowed out, so nothing tripped. What is missing is a
check on how full the records are, not how many there are.

So this reports per field, and treats a populated field going empty as the
regression it is. A refresh is allowed to add talks and fill fields; it is not
allowed to take descriptions, channels, dates or tags away, because nothing
downstream can tell a field that was never collected from one that was lost.

    python3 refresh_report.py                 # markdown to stdout
    python3 refresh_report.py --base HEAD     # against a different commit

Exit codes are meant for CI: 0 clean, 1 could not read a baseline, 2 a field
regressed past --tolerance. The report is written either way — the point is to
make a 4,000-file diff reviewable, not to hide it.

Below the field table comes a second one that gates nothing: for the year
collection is scoped to, how many talks each conference has without speakers
and without a transcript, and why the transcript is missing. It is there so a
gap is seen the day it opens rather than at the next audit. A gap is not a
regression — new talks arrive without captions every day — so it never
changes the exit code.

Last comes a list that gates nothing either: conferences read only from
playlists whose newest edition is over a year old. A playlist is one edition,
so the next one never arrives by itself; somebody has to register it.
"""

from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import statistics
import subprocess
import sys

import atu

# Fields worth watching. A refresh legitimately adds to all of them; every one
# of them has also been silently emptied by a throttled run.
FIELDS = ("channel", "description", "year", "speakers", "tags", "published_at", "topics")

# Fraction of the corpus a field may lose before the run is called a
# regression. Small non-zero: re-enumeration does drop the occasional video
# whose uploader deleted it, and that legitimately takes its fields with it.
TOLERANCE = 0.02

# The year the coverage table is about: the one collection is scoped to
# (specs/ARCHITECTURE.md). A constant, not the clock, so the same tree gives
# the same report on any day.
COVERAGE_YEAR = 2026

# What a miss must say to count as members-only. Supadata answers several
# kinds of locked video with HTTP 403 — age-restricted ones too, and one
# detail reads "age-restricted or members-only" without saying which — so the
# status code alone proves nothing. Only this sentence states it outright.
MEMBERS_ONLY = "requires channel membership"

# How old a playlist-only conference's newest edition may be before the next
# one is probably out and unregistered: a year, plus some slack for an event
# that moves by a week.
STALE_DAYS = 375


def committed_talks(ref: str) -> list[dict] | None:
    """The corpus as of `ref`, or None when there is nothing to compare to."""
    try:
        blob = subprocess.run(
            ["git", "show", f"{ref}:data/talks.json"],
            cwd=atu.ROOT, capture_output=True, check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    doc = json.loads(blob)
    return doc["talks"] if isinstance(doc, dict) and "talks" in doc else doc


def filled(talks: list[dict], field: str) -> int:
    return sum(1 for t in talks if t.get(field))


def report(base: list[dict], now: list[dict], tolerance: float) -> tuple[str, bool]:
    """Markdown, and whether anything regressed past the tolerance."""
    base_ids = {t["video_id"] for t in base}
    now_ids = {t["video_id"] for t in now}
    added, dropped = now_ids - base_ids, base_ids - now_ids

    limit = max(1, int(len(base) * tolerance))
    rows, regressed = [], []
    for f in FIELDS:
        was, is_ = filled(base, f), filled(now, f)
        delta = is_ - was
        if delta < -limit:
            regressed.append((f, was, is_))
            mark = "🔴 **lost**"
        elif delta < 0:
            mark = "within tolerance"
        elif delta > 0:
            mark = "gained"
        else:
            mark = "—"
        rows.append(f"| `{f}` | {was:,} | {is_:,} | {delta:+,} | {mark} |")

    out = [
        "## Catalogue refresh",
        "",
        f"**{len(base):,} talks → {len(now):,}** "
        f"({len(added)} added, {len(dropped)} dropped).",
        "",
        "### Field coverage",
        "",
        "| Field | Before | After | Δ | |",
        "|---|---:|---:|---:|---|",
        *rows,
        "",
        f"A field may lose up to {tolerance:.0%} of the corpus "
        f"({limit:,} talks) before it is called a regression.",
    ]

    if regressed:
        out += [
            "",
            "### 🔴 Do not merge as-is",
            "",
            "A refresh that *empties* a field has not found new information — it "
            "has overwritten good records with throttled ones. Nothing "
            "downstream can distinguish a field that was never collected from "
            "one that was lost, so this needs a look before it reaches `main`.",
            "",
            *(f"- `{f}`: {was:,} → {is_:,} (**{is_ - was:+,}**)"
              for f, was, is_ in regressed),
        ]
    else:
        out += ["", "### ✅ No field regressed", ""]

    if added:
        out += ["", "### Talks added", ""]
        by_id = {t["video_id"]: t for t in now}
        for vid in sorted(added)[:40]:
            t = by_id[vid]
            out.append(f"- `{vid}` {t['conference']} — {t['title'][:90]}")
        if len(added) > 40:
            out.append(f"- …and {len(added) - 40} more")

    if dropped:
        out += ["", "### Talks dropped", ""]
        by_id = {t["video_id"]: t for t in base}
        for vid in sorted(dropped)[:40]:
            t = by_id[vid]
            out.append(f"- `{vid}` {t['conference']} — {t['title'][:90]}")
        if len(dropped) > 40:
            out.append(f"- …and {len(dropped) - 40} more")

    return "\n".join(out) + "\n", bool(regressed)


def gap_reason(miss: dict | None) -> str:
    """Why a talk has no transcript, from its `_misses.json` entry (or None).

    `pending`: nothing has been recorded, so the fetcher has not tried yet or
    only ever failed for reasons that are not about the video. `members-only`:
    the video is behind a channel membership and cannot be fetched at all.
    `miss`: every other recorded verdict (no captions, age-restricted, …).
    """
    if miss is None:
        return "pending"
    if MEMBERS_ONLY in (miss.get("detail") or ""):
        return "members-only"
    return "miss"


def coverage_rows(talks: list[dict], misses: dict, have: set[str],
                  year: int = COVERAGE_YEAR) -> list[dict]:
    """One row per conference with a talk in `year`, largest speaker gap first.

    `have` is the ids with a transcript file. A talk in it is never a gap,
    whatever `misses` still says about it.
    """
    by_conf: dict[str, dict] = {}
    for t in talks:
        if t.get("year") != year:
            continue
        r = by_conf.setdefault(t["conference"], {
            "conference": t["conference"], "talks": 0, "no_speakers": 0,
            "no_transcript": 0, "miss": 0, "members_only": 0, "pending": 0,
        })
        r["talks"] += 1
        if not t.get("speakers"):
            r["no_speakers"] += 1
        vid = t.get("id") or t.get("video_id")
        if vid not in have:
            r["no_transcript"] += 1
            r[gap_reason(misses.get(vid)).replace("-", "_")] += 1
    return sorted(by_conf.values(), key=lambda r: (
        -r["no_speakers"], -r["no_transcript"], r["conference"]))


COVERAGE_COLS = ("talks", "no_speakers", "no_transcript", "miss", "members_only", "pending")


def coverage(talks: list[dict], misses: dict, have: set[str],
             year: int = COVERAGE_YEAR) -> str:
    """The markdown table of `coverage_rows`, with a totals row."""
    rows = coverage_rows(talks, misses, have, year)
    cells = lambda r: " | ".join(f"{r[c]:,}" for c in COVERAGE_COLS)  # noqa: E731
    total = {c: sum(r[c] for r in rows) for c in COVERAGE_COLS}
    out = [
        f"### {year} coverage by conference",
        "",
        "Gaps, not regressions: this table never fails a run. `miss` is a "
        "recorded verdict on the video (no captions), `members-only` cannot be "
        "fetched at all, `pending` has not been tried yet.",
        "",
        "| Conference | Talks | No speakers | No transcript | miss | members-only | pending |",
        "|---|---:|---:|---:|---:|---:|---:|",
        *(f"| `{r['conference']}` | {cells(r)} |" for r in rows),
        f"| **Total** | {cells(total)} |",
    ]
    return "\n".join(out) + "\n"


def stale_editions(conferences: list[dict], talks: list[dict],
                   days: int = STALE_DAYS) -> list[dict]:
    """Playlist-only conferences whose newest edition is over `days` old.

    A conference with a channel (or InfoQ) source picks up new editions by
    itself and is never listed. An edition is as old as the median upload date
    of its talks, so one late upload does not make it look new; the year is
    part of its key, because a rolling playlist gives every year one label.
    "Today" is the newest upload date in the corpus, not the clock: the same
    tree gives the same report, and 1 January changes nothing.
    """
    day = lambda t: datetime.date.fromisoformat(t["published_at"][:10])  # noqa: E731
    dated = [t for t in talks if t.get("published_at")]
    if not dated:
        return []
    today = max(map(day, dated))
    editions: dict[str, dict[tuple, list[datetime.date]]] = {}
    for t in dated:
        editions.setdefault(t["conference"], {}).setdefault(
            (t.get("edition") or "", t.get("year") or 0), []).append(day(t))
    rows = []
    for c in conferences:
        types = {s.get("type") for s in c["sources"]}
        # A "videos" seed is a fixed list of one edition, like a playlist.
        if "playlist" not in types or types - {"playlist", "videos"}:
            continue
        if c["slug"] not in editions:
            continue
        date, (name, _) = max((statistics.median_low(d), e)
                              for e, d in editions[c["slug"]].items())
        age = (today - date).days
        if age > days:
            rows.append({"conference": c["slug"], "edition": name,
                         "date": date.isoformat(), "days": age})
    return sorted(rows, key=lambda r: (-r["days"], r["conference"]))


def stale(conferences: list[dict], talks: list[dict]) -> str:
    """The markdown list of `stale_editions`, or "" when there is none."""
    rows = stale_editions(conferences, talks)
    if not rows:
        return ""
    return "\n".join([
        "### Editions that may be missing",
        "",
        "These conferences are read only from playlists, and their newest "
        "edition is over a year old. Look for the next edition's playlist and "
        "register it. This list never fails a run.",
        "",
        "| Conference | Newest edition | Uploaded (median) | Days old |",
        "|---|---|---|---:|",
        *(f"| `{r['conference']}` | {r['edition']} | {r['date']} | {r['days']:,} |"
          for r in rows),
    ]) + "\n"


def load_misses() -> dict:
    """`_misses.json` as it is on disk; no file means no recorded miss."""
    p = atu.TRANSCRIPTS / "_misses.json"
    if not p.exists():
        return {}
    with p.open(encoding="utf-8") as f:
        return json.load(f)


def transcript_ids() -> set[str]:
    """Ids with a transcript file. `_misses.json` is the one file that is not
    a transcript; a leading underscore proves nothing, video ids start with one.
    """
    if not atu.TRANSCRIPTS.is_dir():
        return set()
    return {p.stem for p in atu.TRANSCRIPTS.glob("*.json")} - {"_misses"}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="HEAD",
                    help="commit to compare against (default: HEAD)")
    ap.add_argument("--tolerance", type=float, default=TOLERANCE,
                    help=f"fraction a field may lose (default: {TOLERANCE})")
    ap.add_argument("-o", "--out", type=pathlib.Path,
                    help="also write the report here, relative to the cwd")
    args = ap.parse_args()

    base = committed_talks(args.base)
    if base is None:
        print(f"No committed corpus at {args.base} to compare against.",
              file=sys.stderr)
        sys.exit(1)

    now = atu.load_talks()
    text, regressed = report(base, now, args.tolerance)
    # Appended, never weighed: `regressed` alone decides the exit code.
    text += "\n" + coverage(now, load_misses(), transcript_ids())
    if missing := stale(atu.load_registry()["conferences"], now):
        text += "\n" + missing
    print(text, end="")
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    sys.exit(2 if regressed else 0)


if __name__ == "__main__":
    main()
