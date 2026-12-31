#!/usr/bin/env python3
"""Fetch YouTube transcripts for talks in the knowledge base.

Four routes, tried cheapest first:

  1. youtube-transcript-api — real caption timings ("timing": "exact"), so a
     search hit deep-links to the precise second. Only works from an IP YouTube
     has not flagged, which in practice means a normal home connection: from CI
     runners and cloud containers it returns 429 / "Sign in to confirm you're
     not a bot". A corporate proxy counts as a datacenter IP too.

  2. yt-dlp — also exact, and reaches the caption track through a different
     Innertube client, so it sometimes works when route 1 is refused.

  3. supadata.ai — exact timings fetched from *their* IPs, so the per-IP quota
     below does not apply. Needs SUPADATA_API_KEY and costs a credit a talk.
     A 401/402 (bad key, no credits) retires the route for the run: under
     --source auto the talk falls through to kome, under exact it ends the
     round.

  4. kome.ai — also fetches server-side, free, but returns plain text with no
     timing. Starts are interpolated from word position ("timing":
     "estimated"), which lands you near a quote rather than exactly on it.
     Its response names no caption track either, so a kome record's
     "language" is "en" by assumption — the one route where that field is
     not reported by the supplier.

Not a rung of that ladder: `--source supadata-generate` has supadata transcribe
the audio ("source": "supa-gen") of talks _misses.json already lists, for a
video whose uploader turned captions off. It costs 2 credits a minute, so it
runs only when named, only with --limit, never under CI, and appends its spend
to ~/.config/ai-talks-universe/credits-YYYY-MM.log.

Guards that hold whatever the arguments: it exits before any work when CI or
GITHUB_ACTIONS is set (YouTube blocks CI ranges; a schedule must not spend);
run by a python3 that cannot import yt_dlp, it re-runs itself once under
tools/.venv/bin/python; _misses.json takes only Miss values (Miss.of); and a
run that wrote a transcript ends by printing the sync_catalog/build_index line.

READ THIS BEFORE A BIG RUN. YouTube meters the caption endpoint per egress IP
with an allowance that refills over hours; a consumer connection yields roughly
20-25 talks before it closes, and slowing down does not raise that number. Only
two things do: more egress IPs, or a route that egresses from somebody else's.

    python3 fetch_transcripts.py --probe                  # is this network usable?
    python3 fetch_transcripts.py --priority 1 --limit 25  # ration a sitting
    python3 fetch_transcripts.py --min-year 2026          # spend it on this year
    python3 fetch_transcripts.py --proxy-file ~/proxies.txt --priority 1
    python3 fetch_transcripts.py --source supadata --priority 1
    python3 fetch_transcripts.py --retry-after 20         # park on a block, resume

Given proxies, the fetcher treats each one as a separate identity with its own
allowance: a block benches that identity for --proxy-cooldown minutes and the
run carries on down the others, so N usable IPs is worth roughly N sittings.

A block is *not* recorded as a miss — it says nothing about the video — so a
plain rerun picks the remaining talks straight back up.
data/transcripts/_misses.json means "this video has no captions";
`--retry-misses` forces another attempt.

Re-running will NOT upgrade an estimated transcript to an exact one — it skips
talks already fetched. Delete the ones you want redone first.

Every route asks for LANGUAGES and takes the best track the video offers. A
video whose only captions are off that list is still fetched and filed under
its real language — it has captions, so it is never recorded as a miss — and
the run says so as it saves.

Output: data/transcripts/<video_id>.json
    {"video_id":"...","title":"...","language":"en","timing":"exact",
     "word_count":4210,"segments":[{"start":12.3,"duration":4.1,"text":"..."}]}
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import glob
import importlib
import http.client
import json
import math
import os
import random
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import atu

KOME_API = "https://kome.ai/api/transcript"
SUPADATA_API = "https://api.supadata.ai/v1/transcript"
# Default parallelism for a run that egresses from somebody else's IPs. Their
# rate limit is not published, so 429 backs off and retries rather than being
# fatal, and this is a starting point to raise with --workers, not a ceiling.
OFF_IP_WORKERS = 8
# Sent to supadata and kome — both plain HTTP APIs, neither of them YouTube, so
# there is nothing here a browser string buys. It costs, though: a corporate
# TLS-inspecting proxy (Zscaler here) reads a Chrome UA on an API call as web
# browsing and answers with an HTML "Browser Isolation" interstitial at HTTP
# 200, which arrives as a JSONDecodeError and retires the route. Name the client
# honestly and the same request is passed through untouched. The YouTube routes
# do not use this: youtube-transcript-api and yt-dlp bring their own.
UA = "ai-talks-universe/1.0 (+https://github.com/ppruchnerovic/ai-talks-universe)"

MISSES = atu.TRANSCRIPTS / "_misses.json"

# The interpreter that has the deps (requirements.txt): main() re-runs itself
# there when yt-dlp is not importable, and REEXEC_MARK stops a second hop.
VENV_PYTHON = Path(__file__).resolve().parent / ".venv" / "bin" / "python"
REEXEC_MARK = "ATU_FETCH_REEXECED"
# Either one means a CI runner. Present at all counts, empty included.
CI_VARS = ("CI", "GITHUB_ACTIONS")
FOLLOW_UP = "python3 sync_catalog.py && python3 build_index.py"


def follow_up() -> str:
    """The line to run next, from wherever this was started."""
    tools = Path(__file__).resolve().parent
    try:
        where = os.path.relpath(tools)
    except ValueError:
        where = str(tools)
    return "Next:  " + ("" if where == "." else f"cd {shlex.quote(where)} && ") + FOLLOW_UP

# Preference order. `en` variants first, then the majors these conferences use.
LANGUAGES = ["en", "en-US", "en-GB", "de", "es", "fr", "pt", "it", "nl", "ja", "pl", "uk"]
# Same list for yt-dlp, whose --sub-langs takes patterns. `en.*` catches the
# auto track YouTube names `en-orig`.
YTDLP_SUB_LANGS = "en.*,en,de,es,fr,pt,it,nl,ja,pl,uk"


def base_lang(code: str | None) -> str:
    """'en-US' / 'en-orig' / 'EN' -> 'en'. Nothing in, nothing out.

    Every route names languages differently — youtube-transcript-api returns
    BCP-47 ("en-GB"), yt-dlp names the file after the track ("en-orig"), and
    supadata takes and returns bare ISO 639-1 ("en") — so anything that
    compares them has to compare the base tag.
    """
    return re.split(r"[-_]", (code or "").strip().lower(), maxsplit=1)[0]


# The base tags of LANGUAGES, first occurrence winning, so a comparison against
# a route's own spelling is a dict lookup rather than a scan.
LANG_RANK: dict[str, int] = {}
for _i, _l in enumerate(LANGUAGES):
    LANG_RANK.setdefault(base_lang(_l), len(LANG_RANK))


# What a route says when it cannot name the language. supadata answers "none"
# for a caption track it served but could not identify — ten transcripts in this
# corpus are filed that way — and the rest are the usual placeholders. All of
# them mean the same thing, and "und" is the code that says it.
UNNAMED_LANGS = {"", "none", "null", "nil", "unknown", "und", "zxx"}


def named_lang(code: str | None) -> str:
    """The language as it should be recorded: verbatim, or 'und' if unnameable."""
    code = str(code or "").strip()
    return "und" if code.lower() in UNNAMED_LANGS else code


def lang_ok(code: str | None) -> bool:
    """Is this one of the languages LANGUAGES asks for?

    LANGUAGES is a *preference order for choosing among the tracks a video
    offers*, not a list of what the corpus may hold. So this decides which
    track to ask for and which to prefer on a retry — never whether a talk is
    worth keeping. A video whose only captions are off this list still has
    captions, and writing it to _misses.json would be a lie; see save().
    """
    return base_lang(code) in LANG_RANK


class BlockedError(Exception):
    """YouTube refused this IP, rather than this video."""


class AccountError(Exception):
    """A route refused the account, rather than this video.

    An empty balance or a bad key is not a fact about the talk, and unlike a
    block it is not something another identity would answer differently — so
    it neither benches an egress nor gets cached as a miss.
    """


class TransientError(Exception):
    """The route broke in a way that will probably work next time.

    A timeout, a run of 5xx, a job that never finished. None of them is a
    verdict on the video, so the talk goes back in the queue. Unlike a block it
    benches nothing: what failed was the far end, and our own identities are
    fine.
    """


class RateLimited(TransientError):
    """An off-IP route said 429 for longer than the backoff lasted.

    Its own class rather than BlockedError, because a block benches the
    egress identity the request went through — and a supadata request goes
    through supadata's IPs, not ours. Raised as a block it benched this
    machine's own IP for 45 minutes over a limit that had nothing to do with
    it. Transient, so the talk goes back in the queue and the run continues;
    and printed, so "raise --workers until 429s appear in the log" is advice
    that can actually be followed.
    """


def is_block(e: Exception) -> bool:
    """A network verdict, not a fact about the talk — so never cached as a miss."""
    if isinstance(e, BlockedError):
        return True
    name = type(e).__name__
    return any(k in name for k in ("IpBlocked", "TooManyRequests", "RequestBlocked"))


# HTTP answers that are about the caller or the far end, never the video: bad
# key, no credits (402), proxy auth, rate limit, server trouble. A 403 or 404
# can be the video (members-only, removed), so it is not on this list.
NOT_ABOUT_THE_VIDEO_HTTP = frozenset({401, 402, 407, 408, 429})


def _http_status(e: BaseException) -> int | None:
    """The HTTP status an exception carries, or None (urllib and requests style)."""
    if isinstance(e, urllib.error.HTTPError):
        return e.code
    code = getattr(getattr(e, "response", None), "status_code", None)
    return code if isinstance(code, int) else None


def _chain(e: BaseException):
    """e, then what caused it, then what it was raised while handling.

    `raise X from None` is a deliberate cut, so the chain stops there.
    """
    seen = set()
    while e is not None and id(e) not in seen:
        seen.add(id(e))
        yield e
        e = e.__cause__ if e.__cause__ is not None else (
            None if e.__suppress_context__ else e.__context__)


# The path to the far end failed, or the answer was cut off or garbled: a dead
# proxy, DNS, a reset, an IncompleteRead, a body that is not JSON. None of them
# is the far end saying something about the video. (An HTTP error with a status
# is judged by its status above, not here, though it is an OSError too.)
TRANSPORT_ERRORS = (OSError, http.client.HTTPException, json.JSONDecodeError,
                    UnicodeDecodeError)
# An answer of the wrong shape (`null` where an object was due, a missing key)
# trips one of these in the parsing code. That is the supplier misbehaving, or
# a bug here, not a verdict on the video, so the talk stays retryable. A
# ValueError is a timing that float() cannot read (Supadata, json3); no route
# raises one as a verdict, and youtube-transcript-api's errors do not derive
# from it.
MALFORMED_ANSWER = (AttributeError, TypeError, KeyError, IndexError, ValueError)


# youtube-transcript-api's verdicts on the video, by class name (the module
# must import without the library). Every other exception of that library is
# about the client: an unparsable page, a PO token, a consent or cookie
# failure, a block, a failed request; those stay retryable.
YTA_VIDEO_VERDICTS = frozenset({
    "TranscriptsDisabled", "NoTranscriptFound", "VideoUnavailable", "VideoUnplayable",
    "AgeRestricted", "InvalidVideoId", "NotTranslatable", "TranslationLanguageNotAvailable"})
YTA_CLIENT_SIDE = frozenset({
    "YouTubeDataUnparsable", "PoTokenRequired", "FailedToCreateConsentCookie",
    "CookieError", "CookieInvalid", "CookiePathInvalid", "RequestBlocked", "IpBlocked",
    "YouTubeRequestFailed", "CouldNotRetrieveTranscript", "YouTubeTranscriptApiException"})


def yta_client_side(e: BaseException) -> bool:
    """A youtube-transcript-api failure that is not a verdict on the video.

    Read over the MRO, so a subclass a library upgrade adds counts as client
    side unless it derives from a verdict class."""
    names = [c.__name__ for c in type(e).__mro__]
    if any(n in YTA_VIDEO_VERDICTS for n in names):
        return False
    return any(n in YTA_CLIENT_SIDE for n in names)


def yta_verdict(e: BaseException) -> bool:
    """A youtube-transcript-api verdict on the video, by class name over the MRO."""
    return any(c.__name__ in YTA_VIDEO_VERDICTS for c in type(e).__mro__)


def about_the_video(e: Exception) -> bool:
    """Is this failure a verdict on the talk, and so safe to write to _misses.json?

    That file means "this video has no captions" and `select()` skips every id
    in it on all later runs, so anything recorded there is lost until someone
    passes --retry-misses. A refusal aimed at our IP, at our account, or at
    nobody in particular says nothing about the video and must stay retryable.
    That holds anywhere in the exception's chain: a route that wraps a raw
    HTTP 402 in a LookupError has still been refused for money, not captions,
    and one that wraps a truncated read was never answered at all.

    The default is no: the chain must hold a recognised verdict (a plain
    LookupError, as this module's routes raise one about the video, or a
    youtube-transcript-api class in YTA_VIDEO_VERDICTS), and no link may be
    rejected by the rules above. An exception nobody classified (an XML
    ParseError from an empty caption body, say) stays retryable.
    """
    verdict = False
    for x in _chain(e):
        if is_block(x) or isinstance(x, (AccountError, TransientError)) or yta_client_side(x):
            return False
        code = _http_status(x)
        if code is not None:
            if code in NOT_ABOUT_THE_VIDEO_HTTP or code >= 500:
                return False
            continue
        if isinstance(x, TRANSPORT_ERRORS + MALFORMED_ANSWER):
            return False
        if type(x) is LookupError or yta_verdict(x):
            verdict = True
    return verdict


# What a supplier's free-text reason says, for the two that give one: a failed
# Supadata job and yt-dlp's last line. SERVICE_ERROR_RE is their side (or our
# IP's location) failing, and wins when both match: YouTube words a rate limit
# as "Video unavailable. This content isn't available, try again later".
SERVICE_ERROR_RE = re.compile(
    r"\binternal\b|server error|try again|timed? ?-?out|temporar|overloaded|"
    r"service[ -]unavailable|bad gateway|rate[ -]?limit|limit-exceeded|too many requests|"
    r"\b(?:http|status|code)(?: error)?:? ?5\d\d\b|in your (?:country|location|region)", re.I)
VIDEO_VERDICT_RE = re.compile(
    r"\bno (?:\w+ )?(?:captions?|subtitles?|transcripts?|speech|audio)\b|"
    r"(?:captions?|subtitles?|transcripts?) (?:are |is )?(?:disabled|unavailable|not available)|"
    r"transcript-unavailable|video-not-found|video (?:is )?(?:unavailable|not found|private)|"
    r"private video|has been removed|no longer available|been terminated|copyright|"
    r"members[ -]only|channel member|confirm your age|age[ -]restricted|requires payment", re.I)


def reason_about_the_video(reason: str) -> bool:
    """Does a supplier's own wording say the video has no captions to give?

    The default is no, as in about_the_video(): wording nobody recognised
    leaves the talk retryable."""
    return bool(VIDEO_VERDICT_RE.search(reason)) and not SERVICE_ERROR_RE.search(reason)


class NotAMiss(TypeError):
    """Something tried to record a failure that says nothing about the video."""


_MISS_TOKEN = object()


class Miss(dict):
    """One _misses.json entry: a fact about the video, and the only value
    save_misses() accepts for this run's misses.

    Built only by Miss.of(talk, exc): calling Miss(...) directly raises, and a
    Miss is read-only, so nothing can relabel a checked verdict. A blocked,
    account or transient error, a transport failure, or an HTTP 402 anywhere in
    the chain makes Miss.of raise NotAMiss, so a failure path nobody classified
    crashes loudly rather than filing a talk as captionless for good. It stays
    a dict so callers read it like the records loaded from the file.
    """

    def __init__(self, *a, _token=None, **k):
        if _token is not _MISS_TOKEN:
            raise NotAMiss("build a Miss with Miss.of(talk, exc)")
        super().__init__(*a, **k)
        self._sealed = tuple(sorted(self.items()))

    def intact(self) -> bool:
        """Still what Miss.of checked: dict.update(miss, ...) gets past the
        read-only methods, not past this, which save_misses() asks."""
        return tuple(sorted(self.items())) == getattr(self, "_sealed", None)

    def _read_only(self, *a, **k):
        raise TypeError("a Miss is read-only; save_misses() copies it into the file's map")

    __setitem__ = __delitem__ = __ior__ = _read_only
    clear = pop = popitem = setdefault = update = _read_only

    @classmethod
    def of(cls, t: dict, e: Exception) -> "Miss":
        if not about_the_video(e):
            raise NotAMiss(f"{type(e).__name__} is not a fact about video {t['id']}: "
                           f"{str(e)[:120]}") from e
        return cls(conference=t["conference"], reason=type(e).__name__,
                   detail=str(e)[:200], _token=_MISS_TOKEN)


# --- egress identities -------------------------------------------------------

def redact(url: str) -> str:
    """Proxy URLs carry credentials, and this script prints its egress a lot."""
    return re.sub(r"//[^/@]*@", "//", url)


def normalise_proxy(s: str) -> str:
    """Accept what proxy vendors actually hand you.

    Webshare and most residential pools export `host:port:user:pass` a line at
    a time; typing that back out as a URL by hand is exactly the sort of thing
    that silently produces an unauthenticated proxy and a mystifying 407.
    """
    s = s.strip()
    if "://" in s:
        return s
    parts = s.split(":")
    if len(parts) == 4:
        host, port, user, pw = parts
        user, pw = (urllib.parse.quote(x, safe="") for x in (user, pw))
        return f"http://{user}:{pw}@{host}:{port}"
    return f"http://{s}"


class Egress:
    """One identity to fetch from: a proxy URL, or None for this machine's IP.

    What YouTube meters is an allowance per egress IP, so strikes, fetch count
    and the bench deadline live here rather than in a module global. A blocked
    identity costs the run that identity's remaining share of the round, and
    nothing more.
    """

    def __init__(self, url: str | None):
        self.url = url
        self.label = "direct" if url is None else redact(url)
        self.strikes = 0            # consecutive route-1 failures
        self.fetched = 0
        self.blocked_until = 0.0
        self._api = None

    @property
    def api(self):
        # Built on first use: a pool of 20 proxies should not construct 20
        # sessions for a run that gets blocked after two.
        if self._api is None:
            self._api = build_api(self.url)
        return self._api

    def available(self) -> bool:
        return time.time() >= self.blocked_until


class Pool:
    """The set of egress identities, leased one thread at a time.

    Two parallel requests down the same IP spend that IP's allowance twice as
    fast for no extra throughput — spreading the load is the entire point — so
    an identity is leased exclusively and `--workers` above the pool size just
    queues.
    """

    def __init__(self, urls: list[str | None], cooldown_min: float):
        self.entries = [Egress(u) for u in urls]
        self.cooldown = cooldown_min * 60
        self._cond = threading.Condition()
        self._busy: set[int] = set()

    def acquire(self) -> Egress | None:
        """An idle, unbenched identity. None means every one of them is benched."""
        with self._cond:
            while True:
                free = [e for e in self.entries
                        if e.available() and id(e) not in self._busy]
                if free:
                    e = min(free, key=lambda e: e.fetched)
                    self._busy.add(id(e))
                    return e
                if self.all_benched():
                    return None
                self._cond.wait(timeout=5)      # also re-checks bench expiry

    def release(self, e: Egress) -> None:
        with self._cond:
            self._busy.discard(id(e))
            self._cond.notify_all()

    def bench(self, e: Egress) -> None:
        with self._cond:
            e.blocked_until = time.time() + self.cooldown
            e.strikes = 0
            self._cond.notify_all()

    def all_benched(self) -> bool:
        return all(not e.available() for e in self.entries)

    def recovers_in(self) -> float:
        soonest = min((e.blocked_until for e in self.entries), default=0.0)
        return max(0.0, soonest - time.time())


# --- route 4: kome.ai --------------------------------------------------------

def kome_length_seconds(s: str) -> float:
    """kome.ai reports '26m 12s' / '1h 2m 3s'. Returns 0 if unparseable."""
    m = re.fullmatch(r"\s*(?:(\d+)h\s*)?(?:(\d+)m\s*)?(?:(\d+)s)?\s*", s or "")
    if not m or not (s or "").strip():
        return 0.0
    h, mn, sec = (int(g) if g else 0 for g in m.groups())
    return h * 3600 + mn * 60 + sec


def fetch_kome(video_id: str) -> tuple[list[dict], str, float]:
    """Server-side caption fetch, used when YouTube has flagged this IP.

    Returns plain text with no timing, so starts are interpolated from word
    position across the runtime. Good enough to jump near a quote; not frame
    accurate. Marked timing='estimated' so nothing downstream presents it
    as exact.
    """
    req = urllib.request.Request(
        KOME_API,
        data=json.dumps({"video_id": atu.WATCH.format(vid=video_id),
                         "format": True}).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": UA},
        method="POST",
    )
    last = None
    for attempt in range(4):
        if attempt:
            time.sleep(2 ** attempt + random.uniform(0, 1.5))
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                # kome answered about this video. Everything else below is
                # kome, or the path to it, not answering at all.
                raise LookupError(f"kome: HTTP {e.code}")
            last = e
        except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError,
                http.client.HTTPException) as e:
            last = e
    else:
        # Raised bare, a URLError is neither a block nor an account refusal,
        # so about_the_video() waved a DNS failure or a kome outage into
        # _misses.json as "this video has no captions" — permanently.
        raise TransientError(f"kome: {type(last).__name__} after 4 attempts ({str(last)[:120]})")

    if not isinstance(data, dict):
        raise TransientError(f"kome: answer is {type(data).__name__}, not an object")
    if not isinstance(data.get("transcript"), str):
        # {"error": ...} and the like: kome did not answer about the video.
        raise TransientError(f"kome: answer has no transcript ({str(data)[:120]})")
    text = data["transcript"].strip()
    if data.get("hasMore"):
        # A truncated transcript silently misrepresents the talk — refuse it.
        # It also proves the video has captions, so it is never a miss.
        raise TransientError("kome returned a truncated transcript (hasMore)")
    if not text:
        raise LookupError("kome returned an empty transcript")

    total = kome_length_seconds(str(data.get("length") or ""))
    lines = [l for l in text.splitlines() if l.strip()] or [text]
    # Shared with infoq.py, the other route whose text arrives without timings.
    # The response carries `transcript`, `length` and `hasMore` — no language
    # field, and the request names none — so "en" here is an assumption, not
    # an observation. The other routes report the track they actually read.
    return atu.segment_plain_text(lines, total), "en", total


# --- route 3: supadata.ai ----------------------------------------------------

_supadata_off: list[str] = []   # non-empty once the account's credits ran out


def supadata_key() -> str | None:
    return (os.environ.get("SUPADATA_API_KEY") or "").strip() or None


MAX_RETRY_AFTER = 60.0


def retry_after_seconds(e: urllib.error.HTTPError) -> float:
    """The Retry-After a 429 carries, in seconds, or 0 if it carries none."""
    raw = (e.headers.get("Retry-After") if e.headers else None) or ""
    try:
        return min(MAX_RETRY_AFTER, max(0.0, float(raw)))
    except ValueError:
        return 0.0        # an HTTP-date; the backoff is close enough


def _error_body(e: urllib.error.HTTPError) -> str:
    """The error body, squashed, or "" if it cannot be read (cut off, closed)."""
    try:
        return " ".join(e.read().decode("utf-8", "replace").split())[:160]
    except (OSError, http.client.HTTPException, ValueError):
        return ""


def _supadata_get(url: str, key: str, pace=None) -> tuple[int, dict]:
    req = urllib.request.Request(url, headers={"x-api-key": key, "User-Agent": UA})
    last = None
    for attempt in range(4):
        if attempt:
            time.sleep(2 ** attempt + random.uniform(0, 1.5))
        if pace:
            pace()      # the generate route's polls: every attempt is paced
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = resp.read().decode("utf-8")
                if body.lstrip()[:9].lower().startswith(("<!doctype", "<html")):
                    # HTML at HTTP 200 from a JSON API is not supadata
                    # answering: it is something between here and there
                    # answering for it. Say so once, rather than retrying an
                    # interstitial four times and reporting a parse error.
                    raise TransientError(
                        "supadata: an intercepting proxy returned HTML, not the "
                        "API's JSON — see the UA note at the top of this file")
                return resp.status, (json.loads(body) if body.strip() else {})
        except urllib.error.HTTPError as e:
            if e.code == 429:
                # The one account-level refusal that waiting *does* fix, and
                # with several workers on one key it is the expected way to
                # find the ceiling. Back off and retry; retiring the route on
                # it would let one busy moment cost the rest of the run.
                # Retry-After is honoured where it is sent, capped so a
                # misconfigured header cannot park a worker for an hour.
                last = e
                wait = retry_after_seconds(e)
                print(f"   (supadata: 429 rate limited"
                      f"{f' — waiting {wait:.0f}s' if wait else ''}, attempt {attempt + 1}/4)")
                if wait:
                    time.sleep(wait)
                continue
            if e.code in (401, 402):
                # Account-level, not IP-level: no other proxy and no amount of
                # waiting inside this run fixes it, so retire the route rather
                # than spend a failed request on every remaining talk.
                why = {401: "bad API key", 402: "out of credits"}[e.code]
                if not _supadata_off:
                    print(f"   (supadata: {why} — dropping that route for this run)")
                _supadata_off.append(why)
                # AccountError, not LookupError: retiring the route is about
                # the account, and the talk in flight when the balance hit zero
                # has told us nothing about its captions. As a LookupError it
                # went to _misses.json as "no captions", permanently, and with
                # --workers 32 every request in flight at that moment went with
                # it.
                raise AccountError(f"supadata: {why}")
            if e.code in TRANSPORT_HTTP:
                last = e          # about the path to Supadata, not the video
                continue
            if e.code < 500:
                raise LookupError(f"supadata: HTTP {e.code} {_error_body(e)}")
            last = e
        except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError,
                UnicodeDecodeError, http.client.HTTPException) as e:
            # HTTPException covers IncompleteRead: the connection closed
            # before the body did. Uncaught, about_the_video() took it for a
            # verdict on the video.
            last = e
    if isinstance(last, urllib.error.HTTPError) and last.code == 429:
        # Outlasted the backoff. That is a verdict on how hard we are pushing,
        # not on the video, so the talk goes back in the queue rather than into
        # _misses.json — and the route stays on for everybody else. Not a
        # BlockedError: that would bench this machine's IP, which the request
        # never went through.
        raise RateLimited("supadata: rate limited after 4 attempts — lower --workers")
    # Four attempts of 5xx, timeouts, dropped connections or unreadable JSON.
    # Raised bare, these reached the runners as an HTTPError or a URLError,
    # which about_the_video() would wave through into _misses.json — a supadata
    # outage would have cost a talk each, permanently.
    raise TransientError(f"supadata: {type(last).__name__} after 4 attempts "
                         f"({str(last)[:120]})")


def _supadata_once(video_id: str, key: str,
                   lang: str) -> tuple[list[dict], str, list[str]]:
    """One transcript request, polled to completion. Costs one credit.

    Returns the segments, the language the text actually came back in, and the
    other languages the video offers.
    """
    q = urllib.parse.urlencode({"url": atu.WATCH.format(vid=video_id),
                                "lang": lang,
                                "mode": "native"})
    status, data = _supadata_get(f"{SUPADATA_API}?{q}", key)
    if status == 202 and not data.get("jobId"):
        # Accepted, but nothing to poll: no answer about the captions yet.
        raise TransientError("supadata: accepted (202) without a job id")

    if status == 202:
        job = str(data["jobId"])
        deadline = time.time() + 900
        while True:
            time.sleep(6)
            try:
                _s, data = _supadata_get(f"{SUPADATA_API}/{urllib.parse.quote(job)}", key)
            except LookupError as e:
                # A 4xx on the job URL is about the job, not the captions.
                raise TransientError(f"supadata: job {job} is gone ({str(e)[:120]})") from None
            state = data.get("status")
            if state == "completed":
                break
            if state == "failed":
                # Their job broke unless its reason names the video.
                kind = (LookupError if reason_about_the_video(str(data.get("error")))
                        else TransientError)
                raise kind(f"supadata: job failed ({str(data.get('error'))[:120]})")
            if time.time() > deadline:
                # Their queue was slow, which says nothing about the captions —
                # and the credit is already spent, so the talk must stay
                # fetchable rather than be written off as having none.
                raise TransientError("supadata: job still running after 15 minutes")

    if status != 206 and "content" not in data:
        # {"error": ...} at 200, or a completed job without content: Supadata
        # did not answer about the captions.
        raise TransientError(f"supadata: answer has no content ({str(data)[:120]})")
    content = data.get("content")
    if status != 206 and not content and not isinstance(content, list):
        # null, "" or {} where a list was due is malformed; only an empty list
        # says there are no captions.
        raise TransientError(f"supadata: malformed empty content ({content!r})")
    if not content or isinstance(content, str):
        # 206 lands here too: the account was charged, the video has no captions.
        raise LookupError("supadata: no timed transcript for this video")

    segments = []
    for c in content:
        text = " ".join(str(c.get("text") or "").split())
        if not text:
            continue
        try:
            start = float(c.get("offset") or 0) / 1000.0
            length = float(c.get("duration") or 0) / 1000.0
        except (TypeError, ValueError) as e:
            # A non-numeric timing is the supplier misbehaving, not a verdict
            # on the video's captions: keep the talk retryable.
            raise TransientError(f"supadata: malformed segment timing "
                                 f"({str(e)[:80]})") from e
        segments.append({"start": round(start, 2),
                         "duration": round(max(length, 0.5), 2),
                         "text": text})
    if not segments:
        raise LookupError("supadata returned an empty transcript")
    got = data.get("lang") or content[0].get("lang") or lang
    available = [str(a) for a in (data.get("availableLangs") or []) if a]
    return segments, got, available


def fetch_supadata(video_id: str, key: str) -> tuple[list[dict], str]:
    """Exact timings from a third party's IPs, so the per-IP quota does not bind.

    `mode=native` asks only for captions YouTube already has — one credit, and
    a video with none comes back 206 rather than being transcribed from audio
    at two credits a minute. Anything over 20 minutes is handed back as a job
    to poll, which here is most of the corpus: it fetches longest talks first.

    `lang` is the parameter that decides *which* track, and omitting it is how
    ten English-language talks came back as Devanagari transliterations that
    then indexed as though they were the talk. Supadata does not fail when the
    preferred language is absent — it "will return a transcript in the first
    available language and a list of other available languages" — so asking is
    only half of it: the answer has to be checked, and `availableLangs` is what
    the documented remedy re-requests against. That second request costs a
    second credit, so it is made only when the first answer is off LANGUAGES
    *and* the video demonstrably offers something on it — never on the happy
    path, and never more than once.
    """
    want = base_lang(LANGUAGES[0])
    segments, got, available = _supadata_once(video_id, key, want)
    if lang_ok(got):
        return segments, got

    alt = min((a for a in available
               if lang_ok(a) and base_lang(a) != base_lang(got)),
              key=lambda a: LANG_RANK[base_lang(a)], default=None)
    if alt is None:
        # The video's only captions are in a language this corpus does not ask
        # for. That is not "no captions" and must never be recorded as one —
        # see save(), which keeps the track and files it under its real
        # language.
        return segments, got
    segments, got, _ = _supadata_once(video_id, key, base_lang(alt))
    return segments, got


# --- opt-in route: supadata.ai mode=generate ---------------------------------
#
# AI transcription from the audio, for the talks whose uploader turned captions
# off, so no caption route can ever answer. It is paid by the minute rather
# than by the video, so it is never part of a ladder: only `--source
# supadata-generate` reaches it, only with --limit, never under CI, and only
# for talks _misses.json already says the caption routes gave up on.

GENERATE = "supadata-generate"
GEN_ROUTE = "supa-gen"
# Every verdict on the video from this route starts with this, so the
# _misses.json detail says which route failed and select_generate() can keep a
# second run from paying for the same failure again.
GENERATE_FAILED = "supadata generate failed: "
# What a miss says when the video sits behind a channel membership (the same
# string refresh_report.py counts as members-only). Supadata cannot reach those
# either: "only publicly accessible videos can be transcribed".
MEMBERS_ONLY = "requires channel membership"
# docs.supadata.ai/get-transcript and supadata.ai/pricing, read 2026-12-09:
# "1 generated transcript minute = 2 credits"; job polling is free; requests
# that fail on their side (5xx) are not charged. Rounding of a partial minute
# is not documented, so the ledger rounds up per talk and never under-counts.
GEN_CREDITS_PER_MIN = 2
# Generating is slower than reading a caption track; a job still running after
# an hour is left for a rerun (TransientError), never written off as a miss.
GEN_JOB_DEADLINE = 3600
# The repo's politeness rule for transcript sites, kept for this API too: at
# least a second between the starts of two generate requests, across workers.
GEN_MIN_INTERVAL = 1.0
CONFIG_DIR = (Path(os.environ["ATU_ENV_FILE"]).expanduser().parent
              if os.environ.get("ATU_ENV_FILE")
              else Path.home() / ".config" / "ai-talks-universe")

# HTTP statuses about the path to Supadata, never about a video: a proxy that
# wants credentials, a request the server timed out waiting for. Retried, then
# transient; never a miss, and never "job is gone" while polling.
TRANSPORT_HTTP = (407, 408)

# Accepted generate jobs, by video id, outside the repo like every other HTTP
# cache: a job survives an interrupt or a failed poll, and the next run polls
# it instead of paying for a second one.
GEN_JOBS = Path.home() / ".cache" / "ai-talks-universe" / "supadata-generate-jobs.json"

# What this process may have been charged for, by video id: the credits
# Supadata reported in `x-billable-requests` (0 when it sent none). A request
# whose answer never arrived is in here too, because it may have been accepted.
# run_generate() turns it into the ledger line.
_generate_charged: dict[str, int] = {}
# Talk durations for the route, set by run_generate(): untimed text is spread
# over the real runtime, not over its own word count.
_gen_durations: dict[str, float] = {}
# Videos whose answer was a 206: charged only what the header reports, never
# the runtime price (no transcript was generated).
_gen_header_only: set[str] = set()
_gen_lock = threading.Lock()          # the pacer
_gen_jobs_lock = threading.Lock()     # the job cache
_gen_last = [0.0]
_gen_paced = 0                        # requests the pacer has let through


def generate_credits(duration_s) -> int:
    """What generating a talk this long costs, rounded up to whole minutes."""
    minutes = max(1, math.ceil(float(duration_s or 0) / 60))
    return minutes * GEN_CREDITS_PER_MIN


def ledger_path(day: dt.date | None = None) -> Path:
    """The month's credit ledger refresh_local.sh also reads and writes."""
    return CONFIG_DIR / f"credits-{(day or dt.date.today()):%Y-%m}.log"


def record_spend(credits: int, day: dt.date | None = None) -> Path | None:
    """Append one 'YYYY-MM-DD N' line, the native route's ledger format.

    refresh_local.sh sums the second column to find what is left of the month,
    so a generate run that spent credits outside the daily refresh still
    lowers what the next refresh may spend.
    """
    if credits <= 0:
        return None
    day = day or dt.date.today()
    path = ledger_path(day)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(f"{day:%Y-%m-%d} {credits}\n")
    return path


def _gen_pace() -> None:
    """Hold each generate request until a second after the previous one started."""
    global _gen_paced
    with _gen_lock:
        wait = _gen_last[0] + GEN_MIN_INTERVAL - time.time()
        if wait > 0:
            time.sleep(wait)
        _gen_last[0] = time.time()
        _gen_paced += 1


def _gen_jobs_load() -> dict:
    try:
        return json.loads(GEN_JOBS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _gen_job_get(video_id: str) -> str | None:
    with _gen_jobs_lock:
        return (_gen_jobs_load().get(video_id) or {}).get("jobId")


def _gen_job_set(video_id: str, job: str | None) -> None:
    """Remember (or forget, with None) the accepted job for a video.

    The file is replaced whole (a temp file, then os.replace), so a reader or
    an interrupt never sees it half written; the lock keeps two workers from
    losing each other's entries.
    """
    with _gen_jobs_lock:
        jobs = _gen_jobs_load()
        if job is None:
            if jobs.pop(video_id, None) is None:
                return
        else:
            jobs[video_id] = {"jobId": job, "at": int(time.time())}
        GEN_JOBS.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=GEN_JOBS.parent, prefix=".jobs-", suffix=".json")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(jobs, f, indent=1, sort_keys=True)
            os.replace(tmp, GEN_JOBS)
        except BaseException:
            with contextlib.suppress(OSError):
                os.unlink(tmp)
            raise


def _gen_jobs_prune(fresh: dict) -> None:
    """Forget the jobs whose outcome is on disk: a transcript, or a generate
    verdict *this run* recorded. An older generate miss proves nothing about a
    job a --retry-misses run has just paid for and could not finish."""
    with _gen_jobs_lock:
        jobs = _gen_jobs_load()
    for vid in list(jobs):
        if atu.transcript_path(vid).exists() or str(
                (fresh.get(vid) or {}).get("detail") or "").startswith(GENERATE_FAILED):
            _gen_job_try(vid, None)


def _gen_job_try(video_id: str, job: str | None) -> None:
    """_gen_job_set, but a cache that cannot be written costs nothing.

    The job is already paid for; failing here would leave it unpolled and,
    worse, turn a local disk error into a miss.
    """
    try:
        _gen_job_set(video_id, job)
    except OSError as e:
        print(f"   ({video_id}: could not update the generate job cache {GEN_JOBS}: {e})")


def _billed(resp) -> int:
    headers = getattr(resp, "headers", None)
    try:
        return max(0, int(float((headers.get("x-billable-requests") if headers else None) or 0)))
    except (TypeError, ValueError, AttributeError):
        return 0


def _gen_submit(video_id: str, key: str) -> tuple[int, dict]:
    """The paid request. Never resent once it may have reached Supadata.

    A 5xx is not charged (their docs) and a 429 was refused, so both are
    retried. A timeout, a dropped connection or an unreadable body leaves it
    unknown whether a job was started: resending could buy the same talk
    twice, so the talk is counted as charged and left for a later run.
    """
    q = urllib.parse.urlencode({"url": atu.WATCH.format(vid=video_id), "mode": "generate"})
    req = urllib.request.Request(f"{SUPADATA_API}?{q}",
                                 headers={"x-api-key": key, "User-Agent": UA})
    last = None
    for attempt in range(4):
        if attempt:
            time.sleep(2 ** attempt + random.uniform(0, 1.5))
        _gen_pace()
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                status = resp.status
                billed = _billed(resp)
                # Recorded before the body is read: the header is the charge,
                # whether or not the rest of the answer arrives.
                prev = _generate_charged.get(video_id)
                _generate_charged[video_id] = max(prev or 0, billed)
                if status == 206:
                    _gen_header_only.add(video_id)
                body = resp.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                last = e
                wait = retry_after_seconds(e)
                print(f"   (supadata generate: 429 rate limited"
                      f"{f' — waiting {wait:.0f}s' if wait else ''}, attempt {attempt + 1}/4)")
                if wait:
                    time.sleep(wait)
                continue
            if e.code in (401, 402):
                why = {401: "bad API key", 402: "out of credits"}[e.code]
                if not _supadata_off:
                    print(f"   (supadata: {why} — dropping that route for this run)")
                _supadata_off.append(why)
                raise AccountError(f"supadata: {why}")
            if e.code in TRANSPORT_HTTP:
                # Nothing was processed: a proxy wanted credentials (407) or
                # Supadata gave up waiting for the request (408). Not charged,
                # not about the video: retried like a 5xx.
                last = e
                continue
            if e.code < 500:
                raise LookupError(f"{GENERATE_FAILED}HTTP {e.code} {_error_body(e)}")
            last = e
            continue
        except (urllib.error.URLError, ConnectionRefusedError, socket.gaierror) as e:
            # urllib wraps in URLError only what fails while connecting, in the
            # TLS handshake or while sending (AbstractHTTPHandler.do_open);
            # waiting for the answer fails bare, below. So the request never
            # reached Supadata: not charged, retried like a 5xx.
            last = e
            continue
        except (TimeoutError, ConnectionError, http.client.HTTPException) as e:
            _generate_charged.setdefault(video_id, 0)
            raise TransientError(f"supadata generate: {type(e).__name__} after submitting, "
                                 f"not resent ({str(e)[:100]})") from None
        except UnicodeDecodeError as e:
            # Supadata answered and charged, but the bytes are not its JSON.
            raise TransientError(f"supadata generate: undecodable answer ({e})") from None
        except BaseException:
            # Ctrl-C, or anything else, while the request was in flight: it may
            # have been accepted, so it is counted rather than lost.
            _generate_charged.setdefault(video_id, 0)
            raise
        if body.lstrip()[:9].lower().startswith(("<!doctype", "<html")):
            # A proxy between here and there answered instead (the Zscaler
            # interstitial): the request never reached Supadata.
            if prev is None:
                _generate_charged.pop(video_id, None)
            else:
                _generate_charged[video_id] = prev
            raise TransientError("supadata: an intercepting proxy returned HTML, not the "
                                 "API's JSON — see the UA note at the top of this file")
        try:
            return status, (json.loads(body) if body.strip() else {})
        except json.JSONDecodeError as e:
            raise TransientError(f"supadata generate: unreadable answer ({e})") from None
    if isinstance(last, urllib.error.HTTPError) and last.code == 429:
        raise RateLimited("supadata: rate limited after 4 attempts — lower --workers")
    raise TransientError(f"supadata generate: {type(last).__name__} after 4 attempts "
                         f"({str(last)[:120]})")


def _gen_poll(job: str, key: str) -> dict:
    """Wait for an accepted job. Polling is free, so its failures are retried.

    A 404 here is about the job (results are kept an hour), not the video:
    the cached id is dropped and the talk stays retryable.
    """
    deadline = time.time() + GEN_JOB_DEADLINE
    while True:
        time.sleep(6)
        try:
            _s, data = _supadata_get(f"{SUPADATA_API}/{urllib.parse.quote(job)}", key,
                                     pace=_gen_pace)
        except LookupError as e:
            raise TransientError(f"supadata generate: job {job} is gone ({str(e)[:100]})") from None
        state = data.get("status")
        if state in ("completed", "failed"):
            return data
        if time.time() > deadline:
            raise TransientError(f"supadata generate: job still running after "
                                 f"{GEN_JOB_DEADLINE // 60} minutes")


def fetch_supadata_generate(video_id: str, key: str,
                            duration_s: float | None = None) -> tuple[list[dict], str, str]:
    """Transcribe a talk's audio on Supadata. Returns (segments, lang, timing).

    `lang` is not sent: the docs say generate ignores it and transcribes in
    the video's own language, which the response then names. A content list
    whose every segment carries an offset was measured on the audio, so its
    timing is exact; anything less is spread over the talk's runtime by word
    position and labelled estimated. Account, quota and network failures keep
    their classes; only a verdict on the video becomes a LookupError, and
    every one of those says it came from generate.
    """
    job = _gen_job_get(video_id)
    if job == "":
        # An earlier run's 202 came without a job id: it was charged, and a
        # new request would buy the talk again. Paying again is a choice.
        raise TransientError(f"supadata generate: an earlier request was accepted (202) "
                             f"without a job id and charged; remove {video_id} from "
                             f"{GEN_JOBS} to pay again")
    if job:
        print(f"   ({video_id}: resuming generate job {job}, nothing charged again)")
        status, data = 202, {"jobId": job}
    else:
        status, data = _gen_submit(video_id, key)
        if status == 202 and data.get("jobId"):
            job = str(data["jobId"])
            _gen_job_try(video_id, job)
        elif status == 202:
            # Accepted (and so counted as charged by _gen_submit) but with no
            # job to poll: there is no result yet, so no verdict either. The
            # cache keeps an empty id so a rerun does not buy it again.
            _gen_job_try(video_id, "")
            raise TransientError("supadata generate: accepted (202) without a job id; "
                                 "counted as charged, not resent")
    if status == 202 and job:
        try:
            data = _gen_poll(job, key)
        except TransientError as e:
            if "is gone" in str(e):
                _gen_job_try(video_id, None)
            raise
        # The id stays cached until the outcome is on disk (run_generate's
        # _gen_jobs_prune): a save that fails or a run interrupted now must
        # be able to fetch this result again rather than buy it twice.
        if data.get("status") == "failed":
            err = data.get("error")
            if SERVICE_ERROR_RE.search(str(err)):
                # Their side broke. A failed job has no result to come back
                # for, so its id goes and a later run may submit the talk again.
                _gen_job_try(video_id, None)
                raise TransientError(f"supadata generate: job failed ({str(err)[:120]})")
            if isinstance(err, dict):
                err = err.get("details") or err.get("message") or err.get("error")
            raise LookupError(f"{GENERATE_FAILED}job failed ({str(err)[:120]})")

    content = data.get("content")
    if isinstance(content, list):
        content = [c for c in content if isinstance(c, dict)]    # a null item is no text
    first = content[0] if isinstance(content, list) and content and isinstance(content[0], dict) else {}
    lang = named_lang(data.get("lang") or first.get("lang"))
    total = float(duration_s if duration_s is not None else _gen_durations.get(video_id) or 0)
    if isinstance(content, list) and content and not all(
            isinstance(c, dict) and type(c.get("offset")) in (int, float) and c["offset"] >= 0
            for c in content):
        # A list without a real offset (a number, not a bool, not negative)
        # on every segment has no measured timing to give: keep the words,
        # estimate the starts.
        content = " ".join(str(c.get("text") or "") if isinstance(c, dict) else str(c)
                           for c in content)
    if isinstance(content, str) and content.strip():
        # segment_plain_text never splits inside a line, and a plain-text
        # answer is often one line, which would make one talk-long segment.
        # 25-word pieces keep every word and give it something to chunk.
        words = content.split()
        lines = [" ".join(words[i:i + 25]) for i in range(0, len(words), 25)]
        segments = atu.segment_plain_text(lines, total)
        if segments:
            return segments, lang, "estimated"
    if not isinstance(content, list) or not content:
        # 206, a body without content, or an empty list: Supadata's way of
        # saying it found no speech. Charged or not, it is about the video,
        # unless the body names an error on their side. Only a clear one
        # counts: this route is paid by the minute, so wording nobody
        # recognised stays a miss rather than being bought again.
        said = f"{data.get('error') or ''} {data.get('message') or ''} {data.get('details') or ''}"
        if status != 206 and SERVICE_ERROR_RE.search(said):
            if job:
                _gen_job_try(video_id, None)
            raise TransientError(f"supadata generate: answer has no content ({said.strip()[:120]})")
        why = data.get("message") or data.get("error") or "no speech detected"
        raise LookupError(f"{GENERATE_FAILED}{str(why)[:120]}")
    segments = []
    for c in content:
        text = " ".join(str(c.get("text") or "").split())
        if not text:
            continue
        segments.append({"start": round(float(c["offset"]) / 1000.0, 2),
                         "duration": round(max(float(c.get("duration") or 0) / 1000.0,
                                               0.5), 2),
                         "text": text})
    if not segments:
        raise LookupError(f"{GENERATE_FAILED}empty transcript")
    # Generate answers carry seam fragments whose offset is earlier than the
    # segment before them (9 of the first 11 talks, up to 24 s back). A stable
    # sort puts each where it was spoken and drops no words.
    segments.sort(key=lambda s: s["start"])
    return segments, lang, "exact"


# --- route 2: yt-dlp ---------------------------------------------------------

def ytdlp_binary() -> str | None:
    local = os.path.join(os.path.dirname(sys.executable), "yt-dlp")
    return local if os.path.exists(local) else shutil.which("yt-dlp")


def parse_json3(path: str) -> list[dict]:
    """YouTube's json3 caption format -> our segment shape.

    Auto-generated tracks carry the text twice: real events, plus 'aAppend'
    rollup events that repeat the previous line so the caption box can scroll.
    Keeping those would duplicate most of the transcript.
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = []
    for ev in data.get("events") or []:
        if ev.get("aAppend"):
            continue
        text = " ".join("".join(s.get("utf8", "") for s in (ev.get("segs") or [])).split())
        if not text:
            continue
        out.append({"start": round(float(ev.get("tStartMs", 0)) / 1000.0, 2),
                    "duration": round(max(float(ev.get("dDurationMs", 0)) / 1000.0, 0.5), 2),
                    "text": text})
    return out


# What yt-dlp's last stderr line looks like when the network, not YouTube,
# answered. Matched on the line, not the exit code: yt-dlp exits 1 for both.
YTDLP_NETWORK_RE = re.compile(
    r"unable to download|failed to resolve|name or service not known|nodename nor servname|"
    r"connection (?:refused|reset|aborted|timed out)|timed out|temporary failure|"
    r"network is unreachable|no route to host|proxy|tunnel connection failed|"
    r"remote end closed|eof occurred|ssl|http error 5\d\d|unable to connect|errno",
    re.I)


def fetch_ytdlp(video_id: str, proxy: str | None = None) -> tuple[list[dict], str]:
    exe = ytdlp_binary()
    if not exe:
        # This machine lacks a tool, which says nothing about the video.
        raise TransientError("yt-dlp is not installed (tools/.venv has it)")
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [exe, "--skip-download", "--write-auto-subs", "--write-subs",
               "--sub-langs", YTDLP_SUB_LANGS, "--sub-format", "json3",
               "--no-warnings", "--no-progress",
               "-o", os.path.join(tmp, "%(id)s.%(ext)s"),
               atu.WATCH.format(vid=video_id)]
        if proxy:
            cmd += ["--proxy", proxy]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired:
            # A SubprocessError is neither a block nor an account refusal, so
            # raised bare it went into _misses.json as "no captions".
            raise TransientError("yt-dlp: timed out after 300s")

        found = sorted(glob.glob(os.path.join(tmp, "*.json3")))
        if not found:
            err = (proc.stderr or proc.stdout or "").strip().splitlines()
            detail = err[-1][:160] if err else "no caption file written"
            # yt-dlp reports a throttle in stderr rather than its exit code, so
            # surface it under the name the block handling looks for.
            if "429" in detail or "Too Many Requests" in detail or "not a bot" in detail:
                raise BlockedError(f"yt-dlp: {detail}")
            rc = getattr(proc, "returncode", 0) or 0
            if rc < 0 or (rc != 0 and not err):
                # Killed by a signal, or failed without a word: yt-dlp never
                # gave a verdict on the video.
                raise TransientError(f"yt-dlp: exit {rc} with no caption file and no message")
            if YTDLP_NETWORK_RE.search(detail):
                # The path to YouTube failed, not the video: a dead proxy, a
                # DNS blip, a dropped connection. A proxy that died mid-run
                # used to record every talk it touched as having no captions.
                raise TransientError(f"yt-dlp: {detail}")
            if err and not reason_about_the_video(err[-1]):
                # A diagnostic nobody recognised (an extractor bug, a format
                # error, a rate limit) is not a verdict on the captions.
                raise TransientError(f"yt-dlp: {detail}")
            raise LookupError(f"yt-dlp: {detail}")

        def rank(p: str) -> int:
            tag = os.path.basename(p).split(".")[-2].lower()
            for i, want in enumerate(LANGUAGES):
                if tag == want.lower() or tag.startswith(want.lower()):
                    return i
            return len(LANGUAGES)

        best = min(found, key=rank)
        segments = parse_json3(best)
        if not segments:
            raise LookupError("yt-dlp: caption file had no usable events")
        return segments, os.path.basename(best).split(".")[-2].replace("-orig", "")


# --- route 1: youtube-transcript-api ----------------------------------------

def build_api(proxy: str | None):
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        sys.exit("youtube-transcript-api is not installed:\n"
                 "    pip install -r tools/requirements.txt")
    if proxy:
        from youtube_transcript_api.proxies import GenericProxyConfig

        return YouTubeTranscriptApi(proxy_config=GenericProxyConfig(http_url=proxy,
                                                                    https_url=proxy))
    return YouTubeTranscriptApi()


def pick_and_fetch(api, video_id: str):
    """Return (raw segments, language, is_generated). Prefers a manual track.

    The language returned is the language of the text that was actually
    fetched, not of the track it came from. The last-resort branch translates,
    and reporting the source track's code there would file a talk under a
    language its transcript is not in — the `language` field is the only record
    of what a file contains, so it has to be the one thing that cannot drift.

    That branch also has to be careful in the other direction: a video with a
    track that will not translate into English still has captions, so a failed
    translation falls back to the untranslated track rather than raising. Left
    to propagate, `TranslationLanguageNotAvailable` is neither a block, an
    account refusal nor a transient — so about_the_video() waves it into
    _misses.json as "this video has no captions", which it demonstrably has.
    """
    listing = api.list(video_id)
    transcript = None
    language = None
    try:
        transcript = listing.find_manually_created_transcript(LANGUAGES)
    except Exception:
        try:
            transcript = listing.find_generated_transcript(LANGUAGES)
        except Exception:
            # Nothing on the preference list. A track that translates into it
            # beats one that does not, whatever order the listing is in.
            tracks = list(listing)
            want = base_lang(LANGUAGES[0])
            t = next((t for t in tracks if t.is_translatable),
                     tracks[0] if tracks else None)
            if t is not None:
                transcript, language = t, t.language_code
                if t.is_translatable:
                    try:
                        transcript, language = t.translate(want), want
                    except Exception:
                        pass
    if transcript is None:
        raise LookupError("no transcript tracks")
    fetched = transcript.fetch()
    raw = fetched.to_raw_data() if hasattr(fetched, "to_raw_data") else list(fetched)
    return raw, language or transcript.language_code, transcript.is_generated


def _route_yta(eg: Egress, vid: str):
    raw, lang, generated = pick_and_fetch(eg.api, vid)
    segments = [
        {"start": round(float(s["start"]), 2),
         "duration": round(float(s["duration"]), 2),
         "text": " ".join(str(s["text"]).split())}
        for s in raw if str(s.get("text", "")).strip()
    ]
    if not segments:
        raise LookupError("caption track was empty")
    return segments, lang, generated, "exact"


def _route_ytdlp(eg: Egress, vid: str):
    segments, lang = fetch_ytdlp(vid, eg.url)
    return segments, lang, True, "exact"


def _route_supadata(key: str, vid: str):
    segments, lang = fetch_supadata(vid, key)
    return segments, lang, True, "exact"


def _route_kome(vid: str):
    segments, lang, _total = fetch_kome(vid)
    return segments, lang, True, "estimated"


def _route_supadata_generate(key: str, vid: str):
    segments, lang, timing = fetch_supadata_generate(vid, key)
    return segments, lang, True, timing


def uses_our_ip(source: str) -> bool:
    """Could any route this source allows egress from this machine at all?

    `supadata`, `supadata-generate` and `kome` fetch from somebody else's
    infrastructure, so a run restricted to them has no IP allowance to ration
    and nothing to lease.
    """
    return source in ("auto", "exact", "youtube", "ytdlp")


def off_ip_sources(source: str, key: str | None) -> bool:
    """Is any route available that does not spend this machine's IP allowance?"""
    if source in ("auto", "kome"):
        return True
    return bool(key) and not _supadata_off and source in ("auto", "exact", "supadata", GENERATE)


def fetch_one(eg: Egress | None, vid: str, source: str, key: str | None = None):
    """Walk the routes, cheapest first, exact timings before estimates.

    A block is remembered rather than swallowed: the routes that egress from
    somebody else's IP still get their turn, and if none is configured the
    block is re-raised so the caller can bench that identity. The two routes
    that share our IP are skipped once one of them is blocked — the second
    would only spend a request to be told the same thing. What must never
    happen is a block quietly becoming an estimate: an unfetched talk is
    recoverable, a mislabelled transcript is not.
    """
    plan = []   # (name, uses_our_ip, thunk)
    if source == GENERATE:
        # Paid by the minute: never a rung of the ladder, only ever asked for
        # by name, and then the only route.
        if key and not _supadata_off:
            plan.append((GEN_ROUTE, False, lambda: _route_supadata_generate(key, vid)))
        else:
            raise AccountError(f"supadata generate: "
                               f"{_supadata_off[0] if _supadata_off else 'no API key'}")
        return _run_plan(plan, eg)
    if eg is not None and source in ("auto", "exact", "youtube"):
        if not (source == "auto" and eg.strikes >= 3):
            plan.append(("yt", True, lambda: _route_yta(eg, vid)))
    if eg is not None and source in ("auto", "exact", "ytdlp"):
        plan.append(("ytdlp", True, lambda: _route_ytdlp(eg, vid)))
    if key and not _supadata_off and source in ("auto", "exact", "supadata"):
        plan.append(("supa", False, lambda: _route_supadata(key, vid)))
    if source in ("auto", "kome"):
        plan.append(("kome", False, lambda: _route_kome(vid)))
    if not plan:
        raise BlockedError("every egress is blocked and no off-IP route is configured")
    return _run_plan(plan, eg)


def _run_plan(plan, eg: Egress | None):
    blocked = last = None
    last_ours = True
    for name, ours, run in plan:
        if blocked is not None and ours:
            continue
        try:
            segments, lang, generated, timing = run()
            if name == "yt" and eg is not None:
                eg.strikes = 0
            return segments, lang, generated, timing, name
        except Exception as e:
            if len(plan) == 1:
                raise
            if is_block(e):
                blocked = e
                continue
            if name == "yt" and eg is not None:
                eg.strikes += 1
                if eg.strikes == 3:
                    print(f"   ({eg.label}: youtube-transcript-api keeps failing "
                          f"— yt-dlp from here on)")
            last, last_ours = e, ours
    if blocked is not None and (last is None or last_ours):
        raise blocked
    if blocked is not None:
        # An off-IP route gave a verdict after our IP was refused. The verdict
        # is the answer — supadata saying "no captions" is a fact about the
        # video, and raising the block instead re-selected and re-charged the
        # talk every round — but the block still happened, so it rides along
        # for attempt() to bench the identity.
        last.egress_blocked = blocked
    raise last


# --- selection and bookkeeping ----------------------------------------------

def load_misses() -> dict:
    if MISSES.exists():
        with MISSES.open(encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_misses(misses: dict, fresh: dict) -> None:
    """Fold this run's misses into the file's and write the whole map.

    Never writes a subset: an id leaves _misses.json only when its transcript
    is on disk (a retried miss that now has captions), never because this run
    did not look at it. Both dicts are updated in place. Every value in
    `fresh` must be a Miss (see Miss.of); anything else raises NotAMiss before
    the file is touched.
    """
    for vid, new in fresh.items():
        if not isinstance(new, Miss) or not new.intact():
            raise NotAMiss(f"_misses.json takes only Miss values as Miss.of built "
                           f"them; {vid} has {type(new).__name__} {new!r:.120}")
    for vid, new in fresh.items():
        # A caption route's verdict on a retried talk replaces the entry, but
        # must not wipe the record that a paid generate already failed on it:
        # without it select_generate() would buy the same verdict again.
        old = misses.get(vid) or {}
        mark = old.get("generate_failed") or (
            old.get("detail") if str(old.get("detail") or "").startswith(GENERATE_FAILED) else None)
        rec = dict(new)
        if mark and not str(new.get("detail") or "").startswith(GENERATE_FAILED):
            rec["generate_failed"] = mark
        misses[vid] = rec
    for vid in [v for v in misses if atu.transcript_path(v).exists()]:
        del misses[vid]
        fresh.pop(vid, None)
    atu.write_json(MISSES, misses)


def save(t: dict, segments, lang, generated, timing, source) -> int:
    """Write one transcript, filed under the language it is actually in.

    A track in a language LANGUAGES does not ask for is kept, not discarded and
    not written to _misses.json. Three reasons, and the first is the only one
    that has to hold:

      * it would be a lie. _misses.json means "this video has no captions" and
        select() skips every id in it forever; a video with a Hindi-only track
        has captions, and cached as a miss it is lost.
      * "come back later" is a promise nobody can keep. A retryable non-verdict
        re-selects the talk on every run and spends a credit on it every time,
        and next month's answer is the same track — it never converges, and the
        cost is unbounded.
      * the corpus already holds twelve languages on purpose, so there is no
        line between "de" and "hi" except the preference list, which is about
        *which track to ask for*, not about which talks are worth having.

    So the language is recorded as it came back, and an off-list one is said
    out loud: the field is then the handle for finding these again
    (`language` not matching ^en over data/transcripts/), which a silently
    dropped talk would not have.
    """
    lang = named_lang(lang)    # "und", never a guessed "en"
    if not lang_ok(lang):
        print(f"   ({t['id']}: only a '{lang}' caption track — kept, filed as '{lang}')")
    words = sum(len(s["text"].split()) for s in segments)
    atu.write_json(atu.transcript_path(t["id"]), {
        "video_id": t["id"],
        "title": t["title"],
        "conference": t["conference"],
        "language": lang,
        "auto_generated": bool(generated),
        "source": source,
        "timing": timing,          # "exact" or "estimated"
        "word_count": words,
        "segments": segments,
    }, compact=True)
    _written.append(t["id"])
    return words


def video_wanted(vid: str, args) -> bool:
    """--video narrows a run to the named videos; it never widens one.

    Every other rule of select() and select_generate() still applies, so a
    named members-only video or a talk that is not a miss is still not bought.
    """
    videos = getattr(args, "videos", None)
    return not videos or vid in videos


def select(talks: list[dict], args, misses: dict) -> list[dict]:
    out = []
    for t in talks:
        if not atu.is_youtube_id(t["id"]):
            continue                      # an InfoQ-only talk: no video to fetch from
        if not video_wanted(t["id"], args):
            continue
        if args.only and t["conference"] not in args.only:
            continue
        if args.priority and t["priority"] > args.priority:
            continue
        if args.min_duration and (t["duration_min"] or 0) < args.min_duration:
            continue
        if not atu.year_wanted(t.get("year"), args):
            continue
        if atu.transcript_path(t["id"]).exists() or t["id"] in misses:
            continue
        out.append(t)
    # Highest-priority conferences first, then longest talks: a 45-minute
    # session carries more of what this corpus exists to find than a 6-minute
    # product spot, and the quota is the scarce thing.
    out.sort(key=lambda t: (t["priority"], -(t["duration_s"] or 0)))
    return out


def select_generate(talks: list[dict], args, misses: dict) -> list[dict]:
    """The talks a `supadata-generate` run may spend on.

    Only known misses: a talk the caption routes never tried may well have
    captions, at one credit rather than two a minute. Never a members-only
    video (Supadata cannot reach it either), and never one whose generate
    already failed, unless --retry-misses asks for it: paying twice for the
    same verdict is the quiet way this route could waste money. Never a talk
    whose runtime is unknown either, since its price is unknown.
    """
    out = []
    for t in talks:
        miss = misses.get(t["id"])
        if miss is None or not atu.is_youtube_id(t["id"]):
            continue
        if not video_wanted(t["id"], args):
            continue
        detail = str(miss.get("detail") or "")
        if MEMBERS_ONLY in detail:
            continue
        if ((detail.startswith(GENERATE_FAILED) or miss.get("generate_failed"))
                and not getattr(args, "retry_misses", False)):
            continue
        if args.only and t["conference"] not in args.only:
            continue
        if args.priority and t["priority"] > args.priority:
            continue
        if args.min_duration and (t["duration_min"] or 0) < args.min_duration:
            continue
        if not atu.year_wanted(t.get("year"), args):
            continue
        if atu.transcript_path(t["id"]).exists():
            continue
        if not t.get("duration_s"):
            continue          # an unknown runtime is an unknown price
        out.append(t)
    out.sort(key=lambda t: (t["priority"], -(t["duration_s"] or 0)))
    return out


BLOCK_ADVICE = (
    "\n!! Every egress is rate limited. Stopping so the rest stay retryable.\n"
    "   Wait a few hours, switch networks (a phone hotspot resets it), or add\n"
    "   IPs with --proxy / --proxy-file. A corporate VPN egresses from a\n"
    "   datacenter range and is blocked hardest — drop it before retrying.\n"
    "   SUPADATA_API_KEY buys exact timings that ignore the IP quota entirely.\n"
    "   Blocked talks are NOT recorded as misses, so a plain rerun picks\n"
    "   them up.\n"
)

ACCOUNT_ADVICE = (
    "\n!! The off-IP route refused the account ({why}). Stopping so the rest\n"
    "   stay retryable — nothing here was recorded as a miss.\n"
    "   Top up the supadata account, or run the free routes with\n"
    "   --source exact; those spend this machine's IP allowance instead.\n"
)


def stop_advice(e: Exception) -> str:
    """What to print when a round ends with nothing left to fetch with."""
    return ACCOUNT_ADVICE.format(why=e) if isinstance(e, AccountError) else BLOCK_ADVICE


def attempt(pool: Pool, t: dict, args, key: str | None, tries: int | None = None):
    """One talk, on one leased identity. Returns (words, timing, source).

    A block says nothing about the talk, so while any other identity is still
    standing the talk is retried there rather than deferred to the next round.
    Otherwise each identity, as it hits its limit, would cost a talk it never
    actually refused — with a pool of twenty that is twenty talks a round.
    """
    # One shot per identity, plus one for the routes that need none. Capped,
    # because a talk that has been refused by eight IPs is better left to the
    # next round than allowed to walk the whole pool.
    #
    # A source that cannot touch our IP has nothing to lease. The pool exists
    # so that two workers never spend one IP's allowance at once; supadata
    # spends somebody else's, so leasing anyway would pin the whole run to the
    # single direct identity and make --workers a lie. It is also the reason
    # not to pace: --min-delay meters an allowance this route does not draw on.
    off_ip_only = not uses_our_ip(args.source)
    tries = tries or (1 if off_ip_only else min(len(pool.entries) + 1, 8))
    for remaining in range(tries - 1, -1, -1):
        eg = None if off_ip_only else pool.acquire()   # None: every one benched
        try:
            if eg is not None:
                time.sleep(random.uniform(args.min_delay, args.max_delay))
            try:
                segments, lang, generated, timing, source = fetch_one(
                    eg, t["id"], args.source, key)
            except Exception as e:
                block = e if is_block(e) else getattr(e, "egress_blocked", None)
                if eg is not None and block is not None:
                    pool.bench(eg)
                    print(f"   {eg.label} rate limited after {eg.fetched} fetched "
                          f"— benched {args.proxy_cooldown:g} min")
                    if is_block(e) and remaining and not spent(pool, args, key):
                        continue
                raise
            if eg is not None and source in ("yt", "ytdlp"):
                eg.fetched += 1
            try:
                words = save(t, segments, lang, generated, timing, source)
            except OSError as e:
                # This machine failed to write, which says nothing about the
                # video: the talk stays retryable (a paid generate job is
                # still cached and is fetched again, not bought again).
                raise TransientError(f"could not save the transcript: {e}") from e
            return words, timing, source
        finally:
            if eg is not None:
                pool.release(eg)


def probe(pool: Pool, talks: list[dict], source: str, key: str | None) -> int:
    """One request per identity, to find out what this sitting is worth."""
    todo = [t for t in talks if not atu.transcript_path(t["id"]).exists()]
    if not todo:
        print("nothing left to fetch")
        return 0

    # An `auto` probe that fell through to kome would report "works" for an IP
    # that is entirely spent, which is the opposite of what a probe is for.
    per_ip = "exact" if source == "auto" else source
    usable = 0
    if per_ip != "supadata":
        for eg, t in zip(pool.entries, todo):
            print(f"{eg.label:<34} probing with: {t['title'][:40]}")
            try:
                segments, lang, _g, timing, src = fetch_one(eg, t["id"], per_ip, None)
            except Exception as e:
                verdict = ("BLOCKED — spent" if is_block(e)
                           else f"failed: {type(e).__name__}")
                print(f"  {verdict}: {str(e)[:120]}")
                continue
            usable += 1
            words = sum(len(s["text"].split()) for s in segments)
            print(f"  ok — {words:,} words via {src} ({timing} timings, {lang})")

    if key and source in ("auto", "exact", "supadata"):
        t = todo[len(pool.entries) % len(todo)]
        print(f"{'supadata':<34} probing with: {t['title'][:40]}  (spends 1 credit)")
        try:
            segments, lang, _g, timing, src = fetch_one(None, t["id"], "supadata", key)
            usable += 1
            words = sum(len(s["text"].split()) for s in segments)
            print(f"  ok — {words:,} words via {src} ({timing} timings, {lang})")
        except Exception as e:
            print(f"  failed: {type(e).__name__}: {str(e)[:120]}")

    print(f"\n{usable} usable route(s). "
          + ("Go." if usable else "Nothing here will fetch — see --help."))
    return 0 if usable else 1


def build_pool(args) -> Pool:
    urls: list[str | None] = [normalise_proxy(p) for p in args.proxy]
    if args.proxy_file:
        with open(os.path.expanduser(args.proxy_file), encoding="utf-8") as f:
            for line in f:
                line = line.split("#")[0].strip()
                if line:
                    urls.append(normalise_proxy(line))
    seen, uniq = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    # With proxies configured, the local IP stays out of it unless asked for:
    # it is usually the one already spent, and the reason to buy IPs is to stop
    # burning it. Without any, it is all there is.
    if not uniq or args.with_direct:
        uniq.insert(0, None)
    return Pool(uniq, args.proxy_cooldown)


def refuse_ci() -> None:
    """Exit with the reason when CI or GITHUB_ACTIONS is set, before any work.

    YouTube blocks CI IP ranges outright, so the free routes would only burn
    requests, and a paid route run from a schedule spends credits with nobody
    watching. Every route and --probe stop here.
    """
    for var in CI_VARS:
        if var in os.environ:
            sys.exit(f"fetch_transcripts.py never runs in CI ({var} is set): YouTube "
                     "blocks CI IP ranges, and a paid route would spend credits "
                     "unattended. Run it from a home connection.")


def reexec_into_venv() -> None:
    """Re-run this script under tools/.venv/bin/python when yt-dlp is missing.

    The deps and the yt-dlp binary live in that venv (ytdlp_binary() looks
    beside the interpreter), so `python3 fetch_transcripts.py` from a shell
    that lacks them would quietly lose a route. REEXEC_MARK, inherited by the
    new process, stops a venv without yt-dlp from re-exec'ing forever.
    """
    try:
        importlib.import_module("yt_dlp")
        return
    except ImportError:
        pass
    if os.environ.get(REEXEC_MARK) is not None or not Path(VENV_PYTHON).exists():
        return
    os.environ[REEXEC_MARK] = "1"
    exe = str(VENV_PYTHON)
    print(f"yt-dlp is not importable by {sys.executable}; re-running under {exe}",
          file=sys.stderr, flush=True)
    sys.stdout.flush()
    os.execv(exe, [exe, str(Path(__file__).resolve()), *sys.argv[1:]])


def main() -> None:
    refuse_ci()
    reexec_into_venv()
    # Set by save() for each transcript written; the follow-up line is printed
    # in the finally below, so an interrupted or failed run still names it.
    _written.clear()
    try:
        _main()
    finally:
        if _written:
            print(follow_up())


_written: list[str] = []


def _main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source",
                    choices=("auto", "exact", "youtube", "ytdlp", "supadata", GENERATE, "kome"),
                    default="auto",
                    help="auto: exact timings if YouTube allows it, else kome.ai. "
                         "exact: never fall back to estimates. "
                         f"{GENERATE}: paid AI transcription from the audio "
                         f"({GEN_CREDITS_PER_MIN} credits a minute) for known misses "
                         "only; needs --limit, never runs under auto/exact or CI")
    ap.add_argument("-c", "--conference", action="append", dest="only", default=[])
    ap.add_argument("--priority", type=int,
                    help="only conferences at or above this registry priority")
    ap.add_argument("--min-duration", type=int, default=0, metavar="MINUTES")
    atu.add_year_args(ap)
    ap.add_argument("--limit", type=int, help="only attempt the first N talks")
    ap.add_argument("--video", action="append", dest="videos", default=[], metavar="ID",
                    help="only this video id; repeatable. An id not in the catalogue "
                         "is an error. Narrows the other filters, never widens them")
    ap.add_argument("--workers", type=int, default=None,
                    help="parallel fetches (default: one per egress identity, min 2, "
                         f"max 8; {OFF_IP_WORKERS} for --source supadata/kome, which "
                         "lease no identity). On the our-IP sources each identity "
                         "is still used by one worker at a time, so raising this "
                         "past the pool size only queues")
    ap.add_argument("--retry-misses", action="store_true")
    ap.add_argument("--probe", action="store_true",
                    help="fetch one transcript per egress and report what works")
    ap.add_argument("--proxy", action="append", default=[], metavar="URL",
                    help="http(s) proxy, repeatable. Accepts a URL or the "
                         "host:port:user:pass line proxy vendors export")
    ap.add_argument("--proxy-file", metavar="PATH",
                    help="one proxy per line (# comments allowed); each is a "
                         "separate quota, and a blocked one is benched, not fatal")
    ap.add_argument("--proxy-cooldown", type=float, default=45, metavar="MINUTES",
                    help="how long a blocked identity sits out (default 45)")
    ap.add_argument("--with-direct", action="store_true",
                    help="also use this machine's own IP when proxies are configured")
    ap.add_argument("--min-delay", type=float, default=3.0)
    ap.add_argument("--max-delay", type=float, default=7.0)
    ap.add_argument("--retry-after", type=float, default=0, metavar="MINUTES",
                    help="when every identity is blocked, wait at least this long "
                         "and resume where it stopped. 0 (default) stops")
    ap.add_argument("--max-rounds", type=int, default=24)
    args = ap.parse_args()

    talks = atu.load_talks()
    if args.videos:
        known = {t["id"] for t in talks}
        unknown = [v for v in args.videos if v not in known]
        if unknown:
            sys.exit(f"--video: not in the catalogue: {', '.join(unknown)}")
    atu.TRANSCRIPTS.mkdir(parents=True, exist_ok=True)
    # `misses` is what _misses.json holds and is always loaded whole, so every
    # write keeps the entries this run never touched. `--retry-misses` changes
    # only what select() skips: the misses recorded during this run (so a
    # second round does not retry them again), not the file's.
    misses = load_misses()
    fresh: dict = {}
    skip = fresh if args.retry_misses else misses
    pool = build_pool(args)
    key = supadata_key()
    if args.workers is None:
        # One worker per identity is right when an IP allowance is the limit.
        # An off-IP-only run is limited by the far end's rate limit instead, so
        # the pool size says nothing about how many requests are sensible.
        args.workers = (OFF_IP_WORKERS if not uses_our_ip(args.source)
                        else max(2, min(len(pool.entries), 8)))

    if args.source in ("supadata", GENERATE) and not key:
        sys.exit(f"--source {args.source} needs SUPADATA_API_KEY in the environment")
    if args.source == GENERATE:
        # Every refusal here comes before the first request: this route is
        # paid by the minute, so a run without a cap, a probe, or a run from a
        # schedule must never get as far as spending.
        if not args.limit or args.limit < 1:
            sys.exit(f"--source {GENERATE} needs --limit N: it costs "
                     f"{GEN_CREDITS_PER_MIN} credits per minute of audio")
        if args.probe:
            sys.exit(f"--probe never spends on {GENERATE}; probe with --source supadata")
    if args.limit and args.retry_after:
        print("note: --limit caps the run at one round, so --retry-after will not resume it")
    print(f"egress: {', '.join(e.label for e in pool.entries)}"
          f"{' + supadata' if key else ''} · {args.workers} workers")

    if args.probe:
        # With the real misses, not {}: the probe takes the next unfetched
        # talk, and once a scope is complete that is a known no-captions
        # video, which reported a healthy IP as "failed: LookupError".
        sys.exit(probe(pool, select(talks, args, misses), args.source, key))

    if args.source == GENERATE:
        run_generate(talks, misses, fresh, pool, args, key)
        return

    total_ok = total_fail = 0
    for rnd in range(1, args.max_rounds + 1):
        # Each round re-derives its work from disk, so a blocked round costs
        # nothing but time — nothing is lost and nothing is refetched.
        todo = select(talks, args, skip)
        have = sum(1 for t in talks if atu.transcript_path(t["id"]).exists())
        off_year = sum(1 for t in talks if not atu.year_wanted(t.get("year"), args))
        label = f"round {rnd}: " if rnd > 1 else ""
        print(f"{label}{len(talks)} talks · {have} already fetched · "
              f"{len(misses)} known misses · "
              f"{f'{off_year} outside the year filter · ' if off_year else ''}"
              f"{len(todo)} selected\n")
        if not todo:
            break
        if args.limit:
            todo = todo[: args.limit]

        runner = run_parallel if args.workers > 1 else run_serial
        ok, fail, blocked = runner(pool, todo, fresh, args, key)
        total_ok += ok
        total_fail += fail
        save_misses(misses, fresh)

        if not blocked or not args.retry_after or args.limit:
            break
        if rnd == args.max_rounds:
            print(f"\ngiving up after {rnd} blocked rounds — rerun when the quota recovers")
            break
        # Resuming before the identities come off the bench just spends a round
        # discovering they are still benched.
        wait = max(args.retry_after * 60, pool.recovers_in())
        print(f"waiting {wait / 60:.0f} min for the quota to recover, then resuming "
              f"({total_ok} fetched so far)\n", flush=True)
        try:
            time.sleep(wait)
        except KeyboardInterrupt:
            print("\ninterrupted — finished work is saved, rerun to continue")
            break

    save_misses(misses, fresh)
    print(f"\ndone: {total_ok} fetched, {total_fail} missed. Misses recorded in {MISSES.name}")


def run_generate(talks, misses, fresh, pool, args, key) -> None:
    """One capped round of paid transcription; the spend goes in the ledger.

    The ledger line is written in `finally`, so an interrupt or an account
    error mid-run still records what Supadata has already charged.
    """
    todo = select_generate(talks, args, misses)
    durations = {t["id"]: t.get("duration_s") for t in talks}
    print(f"{len(todo)} known misses this route may transcribe · "
          f"running {min(len(todo), args.limit)} (--limit {args.limit})\n")
    todo = todo[: args.limit]
    print(f"about {sum(generate_credits(t.get('duration_s')) for t in todo):,} credits "
          f"at {GEN_CREDITS_PER_MIN} a minute, from the catalogue's runtimes (a resumed "
          f"job costs nothing again)\n")
    _generate_charged.clear()
    _gen_header_only.clear()
    _gen_durations.clear()
    _gen_durations.update({t["id"]: t.get("duration_s") or 0 for t in todo})
    ok = fail = 0
    try:
        if todo:
            # One talk at a time, whatever --workers says: a paid job is
            # minutes of waiting either way, and a serial run keeps every
            # verdict reached before a Ctrl-C and cannot race a retired route.
            if args.workers > 1:
                print(f"(--source {GENERATE} runs one talk at a time; --workers ignored)")
            ok, fail, _blocked = run_serial(pool, todo, fresh, args, key)
    finally:
        # The ledger first: the money is already spent, and a failure to write
        # the repo's _misses.json must not lose the record of it.
        credits = sum(billed if v in _gen_header_only
                      else max(generate_credits(durations.get(v)), billed)
                      for v, billed in _generate_charged.items())
        try:
            where = record_spend(credits)
            print(f"\ncredits: {credits} charged by {len(_generate_charged)} accepted "
                  f"request(s)" + (f", recorded in {where}" if where else ""))
        finally:
            # A ledger that cannot be written must not cost the verdicts: a
            # failed generate left unrecorded would be bought again.
            save_misses(misses, fresh)
            print(f"done: {ok} fetched, {fail} missed. Misses recorded in {MISSES.name}")
            _gen_jobs_prune(fresh)


def spent(pool: Pool, args, key: str | None) -> bool:
    """Nothing left to fetch with: every IP benched and no route off them.

    When the source never uses our IP the pool is not evidence of anything —
    its identities are idle rather than working, so asking whether they are all
    benched would answer "no" forever and the round would never end.
    """
    if not uses_our_ip(args.source):
        return not off_ip_sources(args.source, key)
    return pool.all_benched() and not off_ip_sources(args.source, key)


def run_parallel(pool, todo, misses, args, key):
    """Threads spend nearly all their time waiting on the network.

    Each worker sleeps before its request, so the request rate per identity is
    roughly 1 / mean-delay however many workers there are.
    """
    from concurrent.futures import ThreadPoolExecutor, as_completed

    blocked = threading.Event()
    ok = fail = done = 0

    def work(t):
        if blocked.is_set():
            raise BlockedError("skipped — run already stopped by a block")
        return attempt(pool, t, args, key)

    with ThreadPoolExecutor(max_workers=args.workers) as pool_ex:
        futures = {pool_ex.submit(work, t): t for t in todo}
        try:
            # This loop is the only thread touching the counters, so no lock.
            for fut in as_completed(futures):
                t = futures[fut]
                try:
                    words, timing, source = fut.result()
                except Exception as e:
                    if not about_the_video(e):
                        # A refusal aimed at our IP or our account says nothing
                        # about this video, so it is neither a miss nor an
                        # attempt. One identity being benched is normal and the
                        # run continues; nothing left to fetch with — every
                        # identity benched, or the off-IP route retired — ends
                        # the round.
                        if not is_block(e):
                            # A block is normal and is reported once, in
                            # BLOCK_ADVICE. The other two are rare enough that
                            # skipping silently would read as a talk that
                            # somehow never ran.
                            print(f"[{done}/{len(todo)}] LEFT {type(e).__name__:<24} "
                                  f"{t['title'][:48]}")
                        if spent(pool, args, key) and not blocked.is_set():
                            blocked.set()
                            print(stop_advice(e))
                        continue
                    done += 1
                    fail += 1
                    misses[t["id"]] = Miss.of(t, e)
                    print(f"[{done}/{len(todo)}] MISS {type(e).__name__:<24} {t['title'][:48]}")
                    continue
                done += 1
                ok += 1
                print(f"[{done}/{len(todo)}] ok   {words:>6,}w {source:<5} {timing:<9} "
                      f"{t['title'][:48]}")
        except KeyboardInterrupt:
            print("\ninterrupted — finished work is saved, rerun to continue")
            pool_ex.shutdown(wait=False, cancel_futures=True)
            return ok, fail, False
    return ok, fail, blocked.is_set()


def run_serial(pool, todo, misses, args, key):
    ok = fail = 0
    blocked = False
    for i, t in enumerate(todo, 1):
        label = t["title"][:52]
        try:
            words, timing, source = attempt(pool, t, args, key)
            ok += 1
            print(f"[{i}/{len(todo)}] ok   {words:>6,}w {source:<5} {timing:<9} {label}")
        except KeyboardInterrupt:
            print("\ninterrupted — progress is saved, rerun to continue")
            break
        except Exception as e:
            if not about_the_video(e):
                kind = ("BLOCKED" if is_block(e) else
                        "REFUSED" if isinstance(e, AccountError) else "LEFT")
                print(f"[{i}/{len(todo)}] {kind}  {label}")
                if spent(pool, args, key):
                    print(stop_advice(e))
                    blocked = True
                    break
                continue
            fail += 1
            misses[t["id"]] = Miss.of(t, e)
            print(f"[{i}/{len(todo)}] MISS {type(e).__name__:<28} {label}")
    return ok, fail, blocked


if __name__ == "__main__":
    main()
