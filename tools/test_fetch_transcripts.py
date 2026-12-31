#!/usr/bin/env python3
"""Offline checks for fetch_transcripts.py — no network, no API key, no proxies.

What is worth testing here is not the HTTP calls but the bookkeeping around
them, because every mistake in it is expensive and quiet: a block recorded as a
miss loses a talk permanently, an estimate returned under --source exact
mislabels one, and a talk dropped on a benched identity costs a fetch nobody
notices. So the egress pool runs against fake allowances and the supadata route
against a faked HTTP layer, and both run in under a second.

    cd tools && python3 test_fetch_transcripts.py
"""

import argparse
import contextlib
import io
import json
import os
import sys
import threading
import time
import types
import urllib.error
import urllib.request

sys.path.insert(0, ".")
import fetch_transcripts as F

# GitHub Actions exports CI and GITHUB_ACTIONS, and main() refuses to start
# under either. Every check here fakes its requests, so main() runs without
# them; the S26 section sets them on purpose. The marker main() leaves when it
# re-execs into tools/.venv keeps it from doing so in the middle of this file.
_CI_ENV = {k: os.environ.pop(k, None) for k in ("CI", "GITHUB_ACTIONS")}
os.environ["ATU_FETCH_REEXECED"] = "1"

# F.time is the time module itself, so this fakes sleeping everywhere — which
# is what we want for backoff and job polling, and not what we want for the
# one check that has to watch a bench deadline actually expire.
_REAL_SLEEP, _REAL_URLOPEN = time.sleep, urllib.request.urlopen
F.time.sleep = lambda s: None

FAILS = []


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  {extra}" if extra and not cond else ""))
    if not cond:
        FAILS.append(name)


print("\n-- enrich.py: what counts as a block --")
import enrich as EN
def enrich_marks(err):
    return any(m.lower() in err.lower() for m in EN.BLOCK_MARKERS)
check("a bot wall is a block", enrich_marks("ERROR: Sign in to confirm you're not a bot"))
check("a 429 is a block", enrich_marks("ERROR: HTTP Error 429: Too Many Requests"))
check("a geo-restricted video is not a block",
      not enrich_marks("ERROR: Video unavailable. The uploader has not made this video available "
                       "in your country — blocked in your country"))
check("a video about robots is not a block", not enrich_marks("ERROR: chatbot video is private"))

print("\n-- proxy parsing and redaction --")
check("url passthrough", F.normalise_proxy("http://a:b@h:1") == "http://a:b@h:1")
check("host:port", F.normalise_proxy("1.2.3.4:8080") == "http://1.2.3.4:8080")
check("webshare host:port:user:pass", F.normalise_proxy("1.2.3.4:8080:us er:p@ss")
      == "http://us%20er:p%40ss@1.2.3.4:8080", F.normalise_proxy("1.2.3.4:8080:us er:p@ss"))
check("redact creds", F.redact("http://user:secret@1.2.3.4:8080") == "http://1.2.3.4:8080")
check("label hides creds", "secret" not in F.Egress("http://u:secret@h:1").label)

print("\n-- pool leasing --")
p = F.Pool([None, "http://a:1", "http://b:2"], cooldown_min=0.01)
a, b, c = p.acquire(), p.acquire(), p.acquire()
check("leases each identity once", len({id(a), id(b), id(c)}) == 3)
check("exclusive lease", a is not b is not c)
for e in (a, b, c): p.release(e); p.bench(e)
check("all benched", p.all_benched())
check("acquire returns None when all benched", p.acquire() is None)
check("recovers_in positive", 0 < p.recovers_in() <= 0.6)
_REAL_SLEEP(0.7)
check("unbenched after cooldown", p.acquire() is not None)

# a blocked identity does not stop the others
p2 = F.Pool(["http://a:1", "http://b:2"], cooldown_min=10)
x = p2.acquire(); p2.release(x); p2.bench(x)
y = p2.acquire()
check("survivor still leasable", y is not None and y is not x)
check("not all benched with one alive", not p2.all_benched())

print("\n-- selection: the year filter --")
# The corpus keeps every year on purpose; what these flags scope is which of it
# is worth a metered fetch. A talk with no year yet is the interesting case:
# excluding it by default is what keeps --min-year honest here, and including it
# on demand is what makes the same flags usable on enrich.py.
# Eleven-character ids, because select() now refuses anything that is not a
# YouTube id — an InfoQ-only talk has no video to fetch a caption track from.
CORPUS = [{"id": f"v{y}aaaaaa", "title": str(y), "conference": "x", "priority": 1,
           "duration_min": 30, "duration_s": 1800, "year": y}
          for y in (2024, 2025, 2026)]
CORPUS.append({"id": "vnoneaaaaaa", "title": "undated", "conference": "x", "priority": 1,
               "duration_min": 30, "duration_s": 1800, "year": None})
CORPUS.append({"id": "iq-a-talk-only-on-infoq", "title": "infoq", "conference": "x", "priority": 1,
               "duration_min": 30, "duration_s": 1800, "year": 2026})
ALL = ["v2024aaaaaa", "v2025aaaaaa", "v2026aaaaaa", "vnoneaaaaaa"]


def sel(**kw):
    a = types.SimpleNamespace(only=[], priority=None, min_duration=0,
                              year=None, min_year=None, include_unknown_year=False)
    a.__dict__.update(kw)
    return [t["id"] for t in F.select(CORPUS, a, {})]


check("no year flags selects everything", sel() == ALL, sel())
check("--year takes that year only", sel(year=[2026]) == ["v2026aaaaaa"], sel(year=[2026]))
check("--year repeated is a set", sel(year=[2024, 2026]) == ["v2024aaaaaa", "v2026aaaaaa"],
      sel(year=[2024, 2026]))
check("--min-year takes that year onwards", sel(min_year=2025) == ["v2025aaaaaa", "v2026aaaaaa"],
      sel(min_year=2025))
check("unknown year is excluded by default", sel(min_year=2026) == ["v2026aaaaaa"],
      sel(min_year=2026))
check("--include-unknown-year keeps it",
      sel(min_year=2026, include_unknown_year=True) == ["v2026aaaaaa", "vnoneaaaaaa"],
      sel(min_year=2026, include_unknown_year=True))
check("--include-unknown-year alone widens nothing",
      sel(include_unknown_year=True) == ALL, sel(include_unknown_year=True))
check("year filter does not disturb the priority/duration sort",
      sel(min_year=2024) == ALL[:3], sel(min_year=2024))
check("an InfoQ-only talk is never selected for a YouTube fetch",
      not any(i.startswith("iq-") for i in sel()), sel())

ap = argparse.ArgumentParser(prog="t")
F.atu.add_year_args(ap)
check("--year parses repeatable ints", ap.parse_args(["--year", "2026", "--year", "2025"]).year
      == [2026, 2025])
err = io.StringIO()
with contextlib.redirect_stderr(err):
    try:
        ap.parse_args(["--year", "2026", "--min-year", "2025"])
        code = None
    except SystemExit as e:
        code = e.code
check("--year and --min-year are mutually exclusive",
      code == 2 and "not allowed with" in err.getvalue(), (code, err.getvalue()))

print("\n-- fetch_one route planning --")
calls = []
def fake(name, exc=None, timing="exact"):
    def run(*a, **k):
        calls.append(name)
        if exc: raise exc
        return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, timing
    return run

eg = F.Egress("http://a:1")
BLOCK = F.BlockedError("429")
MISS = LookupError("no captions")

def patch(yta=None, ytdlp=None, supa=None, kome=None):
    F._route_yta   = (lambda e,v: yta())   if yta else fake("yt")
    F._route_ytdlp = (lambda e,v: ytdlp()) if ytdlp else fake("ytdlp")
    F._route_supadata = (lambda k,v: supa()) if supa else fake("supa")
    F._route_kome  = (lambda v: kome())    if kome else fake("kome", timing="estimated")

# 1. happy path stops at route 1
calls.clear(); patch()
r = F.fetch_one(eg, "v", "auto", "KEY")
check("auto stops at yt", calls == ["yt"] and r[4] == "yt", calls)

# 2. block on route 1 skips route 2 (same IP) and goes to supadata
calls.clear(); patch(yta=fake("yt", BLOCK))
r = F.fetch_one(eg, "v", "auto", "KEY")
check("block skips same-IP route, uses supadata", calls == ["yt","supa"] and r[4]=="supa", calls)

# 3. no key -> block falls to kome (estimated)
calls.clear(); patch(yta=fake("yt", BLOCK))
r = F.fetch_one(eg, "v", "auto", None)
check("block -> kome when no key", calls == ["yt","kome"] and r[3]=="estimated", calls)

# 4. --source exact with no key: block propagates so caller benches the IP
calls.clear(); patch(yta=fake("yt", BLOCK))
try:
    F.fetch_one(eg, "v", "exact", None); check("exact re-raises block", False)
except Exception as e:
    check("exact re-raises block", F.is_block(e) and calls == ["yt"], calls)

# 5. genuine miss on route 1 tries route 2 (not a block)
calls.clear(); patch(yta=fake("yt", MISS))
r = F.fetch_one(eg, "v", "exact", None)
check("miss falls through to ytdlp", calls == ["yt","ytdlp"] and r[4]=="ytdlp", calls)

# 6. no egress left: supadata still runs
calls.clear(); patch()
r = F.fetch_one(None, "v", "exact", "KEY")
check("benched pool still fetches via supadata", calls == ["supa"], calls)

# 7. no egress, no key, exact -> BlockedError not a miss
calls.clear(); patch()
try:
    F.fetch_one(None, "v", "exact", None); check("no route -> BlockedError", False)
except Exception as e:
    check("no route -> BlockedError", F.is_block(e) and calls == [], calls)

# 8. strikes: 3 route-1 failures drop it for auto
eg2 = F.Egress(None); calls.clear(); patch(yta=fake("yt", MISS))
for _ in range(3):
    try: F.fetch_one(eg2, "v", "auto", None)
    except Exception: pass
check("strikes accumulate", eg2.strikes >= 3, eg2.strikes)
calls.clear()
F.fetch_one(eg2, "v", "auto", None)
check("route 1 dropped after 3 strikes", "yt" not in calls, calls)

# 9. never silently estimates under --source exact
calls.clear(); patch(yta=fake("yt", MISS), ytdlp=fake("ytdlp", MISS), supa=fake("supa", MISS))
try:
    F.fetch_one(eg, "v", "exact", "KEY"); check("exact never returns kome", False)
except Exception:
    check("exact never returns kome", "kome" not in calls, calls)

# 10. our IP blocked, then supadata says "no captions": the verdict wins, and
# the block rides along so the identity is still benched.
calls.clear(); patch(yta=fake("yt", BLOCK), supa=fake("supa", MISS))
try:
    F.fetch_one(eg, "v", "exact", "KEY"); check("verdict after block raises", False)
except Exception as e:
    check("an off-IP verdict beats an earlier block",
          isinstance(e, LookupError) and F.about_the_video(e), type(e).__name__)
    check("and carries the block along for benching",
          F.is_block(getattr(e, "egress_blocked", None)), getattr(e, "egress_blocked", None))
# ...but a same-IP verdict after a block is still the block: the yt-dlp
# "no captions" came through an identity that was refused a moment earlier.
calls.clear(); patch(yta=fake("yt", BLOCK), ytdlp=fake("ytdlp", MISS))
try:
    F.fetch_one(eg, "v", "exact", None); check("same-IP verdict after block raises", False)
except Exception as e:
    check("a block is not overridden by a same-IP route", F.is_block(e), type(e).__name__)

# 11. the account being refused is not a block: under auto the talk falls
# through to kome (estimated); under exact it propagates and ends the round.
NOCREDIT = F.AccountError("402 payment required")
calls.clear(); patch(yta=fake("yt", MISS), ytdlp=fake("ytdlp", MISS), supa=fake("supa", NOCREDIT))
r = F.fetch_one(eg, "v", "auto", "KEY")
check("auto: AccountError falls through to kome",
      calls == ["yt","ytdlp","supa","kome"] and r[4] == "kome" and r[3] == "estimated", calls)
calls.clear(); patch(yta=fake("yt", MISS), ytdlp=fake("ytdlp", MISS), supa=fake("supa", NOCREDIT))
try:
    F.fetch_one(eg, "v", "exact", "KEY"); check("exact: AccountError propagates", False)
except Exception as e:
    check("exact: AccountError propagates",
          isinstance(e, F.AccountError) and not F.is_block(e) and not F.about_the_video(e)
          and "kome" not in calls, (type(e).__name__, calls))

print("\n-- supadata: response shapes and error classes --")
class Resp:
    def __init__(self, status, body): self.status, self._b = status, json.dumps(body).encode()
    def read(self): return self._b
    def __enter__(self): return self
    def __exit__(self, *a): return False

def serve(script):
    """script: list of (expected-url-substring, Resp | HTTPError)"""
    seen = []
    def fake(req, timeout=None):
        url = req.full_url; seen.append(url)
        want, out = script.pop(0)
        assert want in url, f"expected {want!r} in {url!r}"
        assert req.get_header("X-api-key") == "K", req.headers
        if isinstance(out, Exception): raise out
        return out
    urllib.request.urlopen = fake
    return seen

def http(code, body=b"{}"):
    return urllib.error.HTTPError("u", code, "err", {}, io.BytesIO(body))

print("\n-- supadata: short video: 200 straight away, ms -> seconds --")
F._supadata_off.clear()
seen = serve([("mode=native", Resp(200, {"lang":"en","content":[
    {"text":"Never gonna","offset":18400,"duration":2040,"lang":"en"},
    {"text":"  give you   up ","offset":20440,"duration":100,"lang":"en"},
    {"text":"","offset":21000,"duration":900}]}))])
segs, lang = F.fetch_supadata("VID", "K")
check("ms -> seconds", segs[0] == {"start":18.4,"duration":2.04,"text":"Never gonna"}, segs[0])
check("whitespace squashed", segs[1]["text"] == "give you up", segs[1])
check("min duration floor", segs[1]["duration"] == 0.5, segs[1])
check("empty text dropped", len(segs) == 2 and lang == "en", (len(segs), lang))
check("url encoded watch link", "watch%3Fv%3DVID" in seen[0], seen[0])

print("\n-- supadata: long video: 202 job, poll until completed --")
F._supadata_off.clear()
seen = serve([
    ("mode=native", Resp(202, {"jobId":"job-1"})),
    ("transcript/job-1", Resp(200, {"status":"queued"})),
    ("transcript/job-1", Resp(200, {"status":"active"})),
    ("transcript/job-1", Resp(200, {"status":"completed","lang":"de",
                                    "content":[{"text":"hallo","offset":1000,"duration":500}]})),
])
segs, lang = F.fetch_supadata("VID", "K")
check("polls job to completion", len(seen) == 4 and segs[0]["start"] == 1.0 and lang == "de", (seen, segs))

print("\n-- supadata: failed job is a miss, not a crash --")
F._supadata_off.clear()
serve([("mode=native", Resp(202, {"jobId":"j2"})),
       ("transcript/j2", Resp(200, {"status":"failed","error":"no captions"}))])
try: F.fetch_supadata("V","K"); check("failed job raises", False)
except LookupError as e: check("failed job raises LookupError", "job failed" in str(e), str(e))

print("\n-- supadata: 206: charged, but no captions -> a real miss, never a block --")
F._supadata_off.clear()
serve([("mode=native", Resp(206, {"content":None}))])
try: F.fetch_supadata("V","K"); check("206 raises", False)
except Exception as e:
    check("206 is a miss not a block", isinstance(e, LookupError) and not F.is_block(e), type(e))

print("\n-- supadata: text=true style string content is refused (we need timings) --")
F._supadata_off.clear()
serve([("mode=native", Resp(200, {"content":"plain text","lang":"en"}))])
try: F.fetch_supadata("V","K"); check("string content refused", False)
except LookupError: check("string content refused", True)

print("\n-- supadata: 402 retires the route, and is never a fact about the video --")
F._supadata_off.clear()
serve([("mode=native", http(402))])
try:
    F.fetch_supadata("V","K")
    check("402 raises", False)
except Exception as e:
    check("402 message", "out of credits" in str(e), str(e))
    # The whole point of the class: run_parallel/run_serial ask
    # about_the_video() before writing _misses.json, and "your account is out
    # of credits" is a fact about the account. As a LookupError this wrote the
    # talk in flight to _misses.json as "no captions", permanently.
    check("402 is an AccountError", isinstance(e, F.AccountError), type(e).__name__)
    check("402 is not about the video", not F.about_the_video(e), type(e).__name__)
    check("402 is not an IP block either", not F.is_block(e), type(e).__name__)
check("402 retires route", bool(F._supadata_off) and not F.off_ip_sources("supadata","K"))
check("kome still counts as off-ip", F.off_ip_sources("auto", None))
F._supadata_off.clear()

print("\n-- supadata: 401 is the same class of refusal as 402 --")
serve([("mode=native", http(401))])
try:
    F.fetch_supadata("V","K")
    check("401 raises", False)
except Exception as e:
    check("401 is an AccountError, not a miss",
          isinstance(e, F.AccountError) and not F.about_the_video(e), type(e).__name__)
F._supadata_off.clear()

# A 206 or a 404 still is a verdict on the video, and must stay one.
check("a real miss is still about the video",
      F.about_the_video(LookupError("no timed transcript for this video")))

print("\n-- supadata: 5xx retried, then succeeds --")
serve([("mode=native", http(500)), ("mode=native", http(503)),
       ("mode=native", Resp(200, {"lang":"en","content":[{"text":"x","offset":0,"duration":1000}]}))])
segs, _ = F.fetch_supadata("V","K")
check("retries 5xx", segs == [{"start":0.0,"duration":1.0,"text":"x"}], segs)

print("\n-- supadata: 429 is backed off and retried, not fatal --")
F._supadata_off.clear()
serve([("mode=native", http(429)), ("mode=native", http(429)),
       ("mode=native", Resp(200, {"lang":"en","content":[{"text":"x","offset":0,"duration":1000}]}))])
segs, _ = F.fetch_supadata("V", "K")
check("429 retried then succeeds", segs == [{"start":0.0,"duration":1.0,"text":"x"}], segs)
check("429 does not retire the route", not F._supadata_off)

print("\n-- supadata: a 429 that outlasts the retries is transient — never a miss, never a bench --")
# A BlockedError benches the identity the request went through, and a supadata
# request goes through supadata's IPs: raised as a block, a busy moment on
# their side benched this machine's own IP for 45 minutes.
F._supadata_off.clear()
serve([("mode=native", http(429))] * 4)
try:
    F.fetch_supadata("V", "K")
    check("persistent 429 raises", False)
except Exception as e:
    check("persistent 429 is RateLimited, a TransientError",
          isinstance(e, F.RateLimited) and isinstance(e, F.TransientError), type(e).__name__)
    check("persistent 429 is not an IP block", not F.is_block(e), type(e).__name__)
    check("persistent 429 is not about the video", not F.about_the_video(e), type(e).__name__)
check("persistent 429 leaves the route on", not F._supadata_off)

print("\n-- supadata: Retry-After is honoured, and the 429 is printed --")
slept = []
F.time.sleep = lambda n: slept.append(n)
out = io.StringIO()
with contextlib.redirect_stdout(out):
    serve([("mode=native", urllib.error.HTTPError("u", 429, "err", {"Retry-After": "7"}, io.BytesIO(b""))),
           ("mode=native", Resp(200, {"lang":"en","content":[{"text":"x","offset":0,"duration":1000}]}))])
    F.fetch_supadata("V", "K")
check("Retry-After's seconds are slept", 7 in slept, slept)
check("the 429 is visible in the log", "429" in out.getvalue(), out.getvalue())
check("a Retry-After beyond the cap is capped",
      F.retry_after_seconds(urllib.error.HTTPError("u", 429, "e", {"Retry-After": "3600"}, None))
      == F.MAX_RETRY_AFTER)
check("an HTTP-date Retry-After falls back to the backoff",
      F.retry_after_seconds(urllib.error.HTTPError("u", 429, "e", {"Retry-After": "Wed, 21 Oct"}, None)) == 0)
F.time.sleep = lambda n: None

print("\n-- yt-dlp: the network failing is not the video failing --")
# Every one of these used to be a LookupError — or, for the timeout, a bare
# SubprocessError — and about_the_video() waved all of them into _misses.json.
import subprocess as _sp

class FakeProc:
    def __init__(self, stderr, returncode=1):
        self.stderr, self.stdout, self.returncode = stderr, "", returncode

def ytdlp_with(stderr=None, exc=None, returncode=1):
    saved = _sp.run
    def fake_run(cmd, **kw):
        if exc: raise exc
        return FakeProc(stderr, returncode)
    _sp.run = fake_run
    F.ytdlp_binary = lambda: "/bin/true"
    try:
        F.fetch_ytdlp("VID")
        return None
    except Exception as e:
        return e
    finally:
        _sp.run = saved

e = ytdlp_with(exc=_sp.TimeoutExpired("yt-dlp", 300))
check("a yt-dlp timeout is transient", isinstance(e, F.TransientError), type(e).__name__)
e = ytdlp_with("ERROR: Unable to download webpage: <urlopen error [Errno -3] Temporary failure in name resolution>")
check("a DNS failure is transient", isinstance(e, F.TransientError), f"{type(e).__name__}: {e}")
e = ytdlp_with("ERROR: Unable to download webpage: Tunnel connection failed: 407 Proxy Authentication Required")
check("a dead proxy is transient", isinstance(e, F.TransientError), f"{type(e).__name__}: {e}")
e = ytdlp_with("ERROR: [youtube] VID: Sign in to confirm you're not a bot.")
check("a bot wall is still a block", F.is_block(e), f"{type(e).__name__}: {e}")
e = ytdlp_with("ERROR: [youtube] VID: Video unavailable. This video is private")
check("a private video is still a verdict on the video",
      isinstance(e, LookupError) and F.about_the_video(e), f"{type(e).__name__}: {e}")
e = ytdlp_with("", returncode=0)
check("no caption file at all (exit 0) is still a verdict", isinstance(e, LookupError), type(e).__name__)
for rc in (-9, 1):
    e = ytdlp_with("", returncode=rc)
    check(f"M21: yt-dlp exit {rc}, no output, no file: TransientError, not a miss",
          isinstance(e, F.TransientError) and not F.about_the_video(e), f"{type(e).__name__}: {e}")

print("\n-- kome: an outage is not a verdict on the video --")
def kome_with(*outs):
    script = list(outs)
    def fake(req, timeout=None):
        out = script.pop(0)
        if isinstance(out, Exception): raise out
        return out
    urllib.request.urlopen = fake
    try:
        F.fetch_kome("VID"); return None
    except Exception as e:
        return e

e = kome_with(*[urllib.error.URLError("[Errno -3] Temporary failure in name resolution")] * 4)
check("four failed connections are transient", isinstance(e, F.TransientError), f"{type(e).__name__}: {e}")
e = kome_with(*[http(503)] * 4)
check("a run of 5xx is transient", isinstance(e, F.TransientError), f"{type(e).__name__}: {e}")
e = kome_with(http(404))
check("a 404 is a verdict on the video", isinstance(e, LookupError) and F.about_the_video(e),
      f"{type(e).__name__}: {e}")
e = kome_with(http(500), Resp(200, {"transcript": "hello there", "length": "1m 0s"}))
check("one 5xx is retried", e is None, e)
# kome names no caption track, so the language is assumed rather than read:
# the docstring says so, and this pins it so a change there is deliberate.
urllib.request.urlopen = lambda req, timeout=None: Resp(
    200, {"transcript": "hello there\nsecond line", "length": "1m 0s"})
segs_k, lang_k, total_k = F.fetch_kome("VID")
check("kome reports the assumed 'en', never a read track",
      lang_k == "en" and total_k == 60.0 and len(segs_k) >= 1, (lang_k, total_k))

print("\n-- supadata: 404 is a per-video miss, route stays on --")
serve([("mode=native", http(404, b'{"error":"video-not-found"}'))])
try: F.fetch_supadata("V","K")
except LookupError as e: check("404 detail surfaced", "404" in str(e) and "video-not-found" in str(e), str(e))
check("404 does not retire route", not F._supadata_off)

print("\n-- supadata: a run of 5xx is the far end failing, not a video --")
# Raised bare these were an HTTPError / URLError, which is neither a block nor
# an AccountError — so about_the_video() waved them into _misses.json and a
# supadata outage cost a talk each, permanently.
F._supadata_off.clear()
serve([("mode=native", http(500))] * 4)
try:
    F.fetch_supadata("V","K")
    check("persistent 5xx raises", False)
except Exception as e:
    check("persistent 5xx is transient, not a miss",
          isinstance(e, F.TransientError) and not F.about_the_video(e), type(e).__name__)
    check("persistent 5xx is not an IP block", not F.is_block(e), type(e).__name__)
    check("persistent 5xx says what failed", "HTTPError" in str(e), str(e))
check("persistent 5xx leaves the route on", not F._supadata_off)

serve([("mode=native", urllib.error.URLError("connection reset"))] * 4)
try:
    F.fetch_supadata("V","K")
    check("persistent timeout raises", False)
except Exception as e:
    check("a dropped connection is transient, not a miss",
          isinstance(e, F.TransientError) and not F.about_the_video(e), type(e).__name__)

print("\n-- supadata: a job that never finishes is retryable, not a miss --")
# The credit is already spent and the captions may well exist; writing the talk
# off as having none would lose it and the credit.
F._supadata_off.clear()
serve([("mode=native", Resp(202, {"jobId":"j3"}))]
      + [("transcript/j3", Resp(200, {"status":"active"}))] * 3)
clock = [1000.0]
_REAL_TIME = F.time.time
F.time.time = lambda: clock[0]
F.time.sleep = lambda s: clock.__setitem__(0, clock[0] + 600)   # 10 min a poll
try:
    F.fetch_supadata("V","K")
    check("stalled job raises", False)
except Exception as e:
    check("a stalled job is transient, not a miss",
          isinstance(e, F.TransientError) and not F.about_the_video(e), type(e).__name__)
F.time.time, F.time.sleep = _REAL_TIME, lambda s: None

# A job that comes back *failed* is still the video's problem, and stays one.
F._supadata_off.clear()
serve([("mode=native", Resp(202, {"jobId":"j4"})),
       ("transcript/j4", Resp(200, {"status":"failed","error":"no captions"}))])
try:
    F.fetch_supadata("V","K")
    check("failed job still raises", False)
except Exception as e:
    check("a failed job is still about the video", F.about_the_video(e), type(e).__name__)

print("\n-- language tags: LANGUAGES is a preference, not a gate --")
# Every route spells a language differently, so anything comparing them has to
# compare base tags: BCP-47 from youtube-transcript-api, a file suffix from
# yt-dlp, bare ISO 639-1 from supadata.
check("regional variant folds to its base", F.base_lang("en-US") == "en", F.base_lang("en-US"))
check("yt-dlp's -orig suffix folds too", F.base_lang("en-orig") == "en", F.base_lang("en-orig"))
check("case and padding fold", F.base_lang("  PT_BR ") == "pt", F.base_lang("  PT_BR "))
check("nothing in, nothing out", F.base_lang(None) == "" and F.base_lang("") == "")
check("a variant of a wanted language is wanted", F.lang_ok("en-GB") and F.lang_ok("de"))
check("a language off the list is not", not F.lang_ok("hi") and not F.lang_ok(None))
# supadata answers "none" for a track it served but could not identify; ten
# transcripts in this corpus are filed under it. It is not a language code.
check("an unnameable language becomes 'und'",
      F.named_lang("none") == F.named_lang("") == F.named_lang(None) == "und",
      (F.named_lang("none"), F.named_lang("")))
check("a real code is recorded verbatim",
      F.named_lang("en-GB") == "en-GB" and F.named_lang(" hi ") == "hi")
check("preference order survives the fold",
      F.LANG_RANK["en"] < F.LANG_RANK["de"] < F.LANG_RANK["fr"] < F.LANG_RANK["uk"],
      F.LANG_RANK)

print("\n-- supadata asks for a language, then checks the answer --")
# Sending no `lang` at all is how ten English talks acquired Devanagari
# transcripts that indexed as though they were the talk. Asking is half of it:
# supadata answers an unavailable language with "the first available language
# and a list of other available languages" rather than an error, so the answer
# has to be read.
F._supadata_off.clear()
seen = serve([("mode=native", Resp(200, {"lang": "en", "content": [
    {"text": "hello", "offset": 0, "duration": 1000}]}))])
segs, lang = F.fetch_supadata("VID", "K")
check("the request states a language", "lang=en&" in seen[0] or "&lang=en" in seen[0], seen[0])
check("an English answer costs one credit", len(seen) == 1 and lang == "en", (seen, lang))

# Off-list answer, English on offer: the documented remedy is to re-request
# against availableLangs, and that is worth the second credit.
F._supadata_off.clear()
seen = serve([
    ("lang=en", Resp(200, {"lang": "hi", "availableLangs": ["hi", "en"],
                           "content": [{"text": "थैंक यू", "offset": 0, "duration": 1000}]})),
    ("lang=en", Resp(200, {"lang": "en", "availableLangs": ["hi", "en"],
                           "content": [{"text": "thank you", "offset": 0, "duration": 1000}]})),
])
segs, lang = F.fetch_supadata("VID", "K")
check("a fallback answer is re-requested against availableLangs", len(seen) == 2, seen)
check("and the English text is what is kept",
      lang == "en" and segs[0]["text"] == "thank you", (lang, segs))

# The retry picks by LANGUAGES order, not by the order the video lists.
F._supadata_off.clear()
seen = serve([
    ("lang=en", Resp(200, {"lang": "hi", "availableLangs": ["fr", "de", "hi"],
                           "content": [{"text": "x", "offset": 0, "duration": 1000}]})),
    ("lang=de", Resp(200, {"lang": "de",
                           "content": [{"text": "hallo", "offset": 0, "duration": 1000}]})),
])
segs, lang = F.fetch_supadata("VID", "K")
check("the retry follows LANGUAGES order", lang == "de" and len(seen) == 2, (lang, seen))

# Nothing on the list is on offer. This is the whole point: it is not an error,
# not a block and above all not a miss — the video has captions.
F._supadata_off.clear()
seen = serve([("lang=en", Resp(200, {"lang": "hi", "availableLangs": ["hi", "ta"],
                                     "content": [{"text": "थैंक यू", "offset": 0,
                                                  "duration": 1000}]}))])
segs, lang = F.fetch_supadata("VID", "K")
check("a foreign-only track is returned, not raised", lang == "hi" and len(segs) == 1, (lang, segs))
check("and costs no second credit", len(seen) == 1, seen)
check("a foreign-only track is not an error at all",
      not F.is_block(LookupError()) and lang == "hi")

# availableLangs missing entirely (older responses) must not crash the check.
F._supadata_off.clear()
seen = serve([("lang=en", Resp(200, {"lang": "hi",
                                     "content": [{"text": "x", "offset": 0,
                                                  "duration": 1000}]}))])
segs, lang = F.fetch_supadata("VID", "K")
check("no availableLangs is survivable", lang == "hi" and len(seen) == 1, (lang, seen))
F._supadata_off.clear()

urllib.request.urlopen = _REAL_URLOPEN

print("\n-- pick_and_fetch reports the language it actually fetched --")


class FakeTranscript:
    def __init__(self, code, translatable=True, into=("en",)):
        self.language_code, self.is_translatable = code, translatable
        self.is_generated, self._into = True, into

    def translate(self, code):
        if not self.is_translatable or code not in self._into:
            raise RuntimeError("TranslationLanguageNotAvailable")
        return FakeTranscript(code, translatable=False)

    def fetch(self):
        return [{"start": 0.0, "duration": 1.0, "text": "hi"}]


class FakeListing(list):
    def __init__(self, tracks, manual=None, generated=None):
        super().__init__(tracks)
        self._manual, self._generated = manual, generated

    def find_manually_created_transcript(self, langs):
        if self._manual is None:
            raise RuntimeError("no manual track")
        return self._manual

    def find_generated_transcript(self, langs):
        if self._generated is None:
            raise RuntimeError("no generated track")
        return self._generated


def picked(listing):
    api = types.SimpleNamespace(list=lambda vid: listing)
    return F.pick_and_fetch(api, "V")


_raw, lang, _g = picked(FakeListing([], manual=FakeTranscript("en-GB", translatable=False)))
check("a preferred track reports its own code", lang == "en-GB", lang)

_raw, lang, _g = picked(FakeListing([FakeTranscript("hi")]))
check("a translated track reports the language translated into", lang == "en", lang)

_raw, lang, _g = picked(FakeListing([FakeTranscript("hi", translatable=False)]))
check("an untranslatable track reports its own language, honestly", lang == "hi", lang)

# The bug in the other direction: TranslationLanguageNotAvailable is neither a
# block, an account refusal nor a transient, so left to propagate it reaches
# _misses.json as "this video has no captions" — for a video that has them.
_raw, lang, _g = picked(FakeListing([FakeTranscript("hi", into=("fr",))]))
check("a failed translation falls back rather than losing the talk", lang == "hi", lang)

_raw, lang, _g = picked(FakeListing([FakeTranscript("hi", translatable=False),
                                     FakeTranscript("ta")]))
check("a translatable track beats an untranslatable one", lang == "en", lang)

try:
    picked(FakeListing([]))
    check("no tracks at all is still a miss", False)
except LookupError as e:
    check("no tracks at all is still a miss", "no transcript tracks" in str(e), str(e))

print("\n-- save() files a transcript under the language it is in --")
written = {}
_REAL_WRITE = F.atu.write_json
F.atu.write_json = lambda path, obj, compact=False: written.update(obj)
TALK = {"id": "vid1", "title": "T", "conference": "c"}
SEG = [{"start": 0.0, "duration": 1.0, "text": "one two three"}]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    words = F.save(TALK, SEG, "en-GB", True, "exact", "yt")
check("the language it was given is the language it records",
      written["language"] == "en-GB", written.get("language"))
check("word count is the segments' words", words == 3, words)
check("an on-list language is saved without comment", out.getvalue() == "", out.getvalue())

out = io.StringIO()
with contextlib.redirect_stdout(out):
    F.save(TALK, SEG, "hi", True, "exact", "supa")
check("a foreign-only track is written, not discarded", written["language"] == "hi",
      written.get("language"))
check("a foreign-only track is never silent",
      "vid1" in out.getvalue() and "hi" in out.getvalue(), out.getvalue())

with contextlib.redirect_stdout(io.StringIO()):
    F.save(TALK, SEG, "", True, "exact", "supa")
check("an unknown language is 'und', never guessed as 'en'",
      written["language"] == "und", written.get("language"))

with contextlib.redirect_stdout(io.StringIO()):
    F.save(TALK, SEG, "none", True, "exact", "supa")
check("supadata's 'none' is recorded as 'und' too",
      written["language"] == "und", written.get("language"))
F.atu.write_json = _REAL_WRITE

print("\n-- a full round against fake allowances --")
ARGS = types.SimpleNamespace(source="exact", min_delay=0, max_delay=0,
                             proxy_cooldown=45, workers=4, limit=None)
F.save = lambda t, segs, lang, gen, timing, source: 100     # no disk writes

ALLOWANCE = {"http://a:1":5, "http://b:2":5, "http://c:3":5}
used = {}
NOCAP = {"talk-7", "talk-13"}      # two videos genuinely have no captions

def fake_fetch_one(eg, vid, source, key):
    if eg is None: raise F.BlockedError("no egress")
    n = used.get(eg.url, 0)
    if n >= ALLOWANCE[eg.url]: raise F.BlockedError("429 from " + eg.label)
    used[eg.url] = n + 1
    if vid in NOCAP: raise LookupError("no transcript tracks")
    return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, "exact", "yt"

F.fetch_one = fake_fetch_one
todo = [{"id": f"talk-{i}", "title": f"Talk {i}", "conference": "x"} for i in range(30)]

pool = F.Pool(list(ALLOWANCE), cooldown_min=45)
misses = {}
t0 = time.time()
ok, fail, blocked = F.run_parallel(pool, todo, misses, ARGS, None)
print(f"   -> ok={ok} fail={fail} blocked={blocked} in {time.time()-t0:.1f}s")

check("pool multiplies the yield", ok == 15 - len(NOCAP), ok)
check("every identity spent its own allowance", used == ALLOWANCE, used)
check("misses recorded only for real misses", set(misses) == NOCAP, set(misses))
check("blocks never recorded as misses",
      all(m["reason"] != "BlockedError" for m in misses.values()), misses)
check("fail count is misses only", fail == len(NOCAP), fail)
check("round reports blocked once exhausted", blocked is True)
check("all identities benched", pool.all_benched())
check("bench is the cooldown, not forever", 44*60 < pool.recovers_in() <= 45*60)

# one identity blocked, the others carry on
used.clear(); ALLOWANCE.update({"http://a:1":1, "http://b:2":40, "http://c:3":40})
pool2 = F.Pool(list(ALLOWANCE), cooldown_min=45); m2 = {}
ok2, fail2, blocked2 = F.run_parallel(pool2, todo, m2, ARGS, None)
check("one dead IP does not stop the run", ok2 == len(todo) - len(NOCAP), ok2)
check("round not reported blocked", blocked2 is False)
check("dead IP benched, others alive", not pool2.all_benched())

# serial path, same guarantees
used.clear(); ALLOWANCE.update({"http://a:1":2, "http://b:2":2, "http://c:3":2})
pool3 = F.Pool(list(ALLOWANCE), cooldown_min=45); m3 = {}
ARGS.workers = 1
ok3, fail3, blocked3 = F.run_serial(pool3, todo, m3, ARGS, None)
check("serial spends every identity", ok3 == 6 and blocked3 is True, (ok3, blocked3))
check("serial records no block as a miss", not any(r["reason"]=="BlockedError" for r in m3.values()), m3)

# with an off-IP route configured, an exhausted pool is not the end of the round
used.clear(); ALLOWANCE.update({"http://a:1":1, "http://b:2":1, "http://c:3":1})
def fetch_with_supa(eg, vid, source, key):
    if eg is None:
        return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, "exact", "supa"
    return fake_fetch_one(eg, vid, source, key)
F.fetch_one = fetch_with_supa
pool4 = F.Pool(list(ALLOWANCE), cooldown_min=45); m4 = {}
ARGS.workers = 4
ok4, fail4, blocked4 = F.run_parallel(pool4, todo, m4, ARGS, "KEY")
check("supadata carries the round past a spent pool", ok4 == len(todo), ok4)
check("not treated as a blocked round", blocked4 is False)
check("spent() knows supadata is a way out", not F.spent(pool4, ARGS, "KEY") and F.spent(pool4, ARGS, None))

print("\n-- a verdict that rode along with a block still benches the identity --")
def fetch_verdict_after_block(eg, vid, source, key):
    if eg is None:
        raise F.BlockedError("no egress")
    e = LookupError("supadata: no timed transcript for this video")
    e.egress_blocked = F.BlockedError("429 from " + eg.label)
    raise e
F.fetch_one = fetch_verdict_after_block
pool4b = F.Pool(["http://a:1"], cooldown_min=45); m4b = {}
ARGS.workers = 1
ok4b, fail4b, blocked4b = F.run_serial(pool4b, [todo[0]], m4b, ARGS, "KEY")
check("the talk is recorded as the miss supadata said it was", set(m4b) == {todo[0]["id"]}, m4b)
check("and the identity the block came through is benched", pool4b.all_benched())

print("\n-- an off-IP source leases nothing, so --workers is real --")
# The pool exists to stop two workers spending one IP's allowance at once. A
# supadata-only run spends somebody else's, so leasing would pin every worker
# to the single direct identity — which is how a 1,391-talk run came to be
# strictly serial. This is the check that it no longer is.
SUPA_ARGS = types.SimpleNamespace(source="supadata", min_delay=9, max_delay=9,
                                  proxy_cooldown=45, workers=4, limit=None)
leased, inflight, peak = [], [0], [0]
lock = threading.Lock()

def fetch_off_ip(eg, vid, source, key):
    leased.append(eg)
    with lock:
        inflight[0] += 1
        peak[0] = max(peak[0], inflight[0])
    _REAL_SLEEP(0.05)          # real, so overlap is observable
    with lock:
        inflight[0] -= 1
    return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, "exact", "supa"

F.fetch_one = fetch_off_ip
pool5 = F.Pool([None], cooldown_min=45); m5 = {}
ok5, fail5, blocked5 = F.run_parallel(pool5, todo, m5, SUPA_ARGS, "KEY")
check("every talk fetched off-IP", ok5 == len(todo) and not m5, (ok5, m5))
check("no identity was ever leased", all(e is None for e in leased), leased[:3])
check("workers ran concurrently", peak[0] > 1, peak[0])
check("min-delay does not pace an off-IP route", not F.uses_our_ip("supadata"))
# An idle pool must not read as "still has options": with no key there is
# nothing left, and the round has to end rather than spin.
check("spent() ignores an idle pool off-IP",
      F.spent(pool5, SUPA_ARGS, None) and not F.spent(pool5, SUPA_ARGS, "KEY"))

print("\n-- the credits running out mid-flight loses no talk --")
# The failure this pins down: 402 raised LookupError, which run_parallel wrote
# to _misses.json — the file that means "this video has no captions" and that
# select() skips forever. _supadata_off only closes the route for talks not yet
# dispatched, so every request already in flight was poisoned, up to --workers
# of them. Credits ~ talks, so a run ending mid-batch is the expected case.
F._supadata_off.clear()
CREDITS = [4]

def fetch_until_broke(eg, vid, source, key):
    with lock:
        left = CREDITS[0]
        CREDITS[0] -= 1
    if left <= 0:
        F._supadata_off.append("out of credits")     # as the real route does
        raise F.AccountError("supadata: out of credits")
    return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, "exact", "supa"

F.fetch_one = fetch_until_broke
pool6 = F.Pool([None], cooldown_min=45); m6 = {}
ok6, fail6, blocked6 = F.run_parallel(pool6, todo, m6, SUPA_ARGS, "KEY")
check("out of credits is never recorded as a miss", m6 == {}, m6)
check("no talk counted as failed", fail6 == 0, fail6)
check("only the paid-for talks came back", ok6 == 4, ok6)
check("the round stops instead of walking the backlog", blocked6 is True, blocked6)
check("every unfetched talk stays retryable", len(todo) - ok6 == 26 and not m6, (ok6, m6))

# The serial path has to make the same promise.
F._supadata_off.clear(); CREDITS[0] = 2
SERIAL_ARGS = types.SimpleNamespace(**{**vars(SUPA_ARGS), "workers": 1})
pool7 = F.Pool([None], cooldown_min=45); m7 = {}
ok7, fail7, blocked7 = F.run_serial(pool7, todo, m7, SERIAL_ARGS, "KEY")
check("serial records no account refusal as a miss", m7 == {} and fail7 == 0, (m7, fail7))
check("serial stops when the account refuses", ok7 == 2 and blocked7 is True, (ok7, blocked7))
F._supadata_off.clear()

# A transient failure ends nothing: the route is still there and may work on
# the very next talk, so the run carries on and the talk waits for a rerun.
FLAKY = {"talk-3", "talk-9"}

def fetch_flaky(eg, vid, source, key):
    if vid in FLAKY:
        raise F.TransientError("supadata: HTTPError after 4 attempts (500)")
    return [{"start":0.0,"duration":1.0,"text":"hi"}], "en", True, "exact", "supa"

F.fetch_one = fetch_flaky
pool8 = F.Pool([None], cooldown_min=45); m8 = {}
ok8, fail8, blocked8 = F.run_parallel(pool8, todo, m8, SUPA_ARGS, "KEY")
check("a transient failure is never a miss", m8 == {} and fail8 == 0, (m8, fail8))
check("the round carries on past it",
      ok8 == len(todo) - len(FLAKY) and blocked8 is False, (ok8, blocked8))

print("\n-- a video whose only captions are foreign is fetched, never missed --")
# _misses.json means "this video has no captions" and select() skips every id
# in it forever. A Hindi-only track is captions, so writing it there would lose
# the talk on a false verdict — and a "retry later" would spend a credit on it
# every run without ever converging, because the track will still be Hindi next
# month. So it is kept, and kept under its real language.
saved = []
F.save = lambda t, segs, lang, gen, timing, source: (saved.append((t["id"], lang)), 100)[1]
F.fetch_one = lambda eg, vid, source, key: (
    [{"start": 0.0, "duration": 1.0, "text": "थैंक यू फॉर कमिंग"}], "hi", True, "exact", "supa")
pool9 = F.Pool([None], cooldown_min=45); m9 = {}
ok9, fail9, blocked9 = F.run_parallel(pool9, todo, m9, SUPA_ARGS, "KEY")
check("a foreign-only track is never recorded as a miss", m9 == {} and fail9 == 0, (m9, fail9))
check("every one of them is fetched", ok9 == len(todo) and blocked9 is False, (ok9, blocked9))
check("and each is filed under the language it is in",
      {lg for _, lg in saved} == {"hi"} and len(saved) == len(todo), saved[:3])


print("\n-- --retry-misses rewrites _misses.json whole, never a subset --")
# A narrow `-c X --retry-misses` run once wrote back only its own misses and
# wiped every other conference's entry: the map it saved had started as {}.
# Retrying changes what select() skips, never what the file keeps.
import importlib
import os
import tempfile
F = importlib.reload(F)               # earlier sections replaced F.save
F.time.sleep = lambda s: None
_tmp = __import__("pathlib").Path(tempfile.mkdtemp())
F.atu.TRANSCRIPTS = _tmp
F.MISSES = _tmp / "_misses.json"
_talk = lambda vid, conf: {"id": vid, "title": vid, "conference": conf, "priority": 1,
                           "duration_min": 30, "duration_s": 1800, "year": 2026}
_TALKS = [_talk("aaaaaaaaaaa", "x"), _talk("bbbbbbbbbbb", "x"), _talk("ccccccccccc", "y")]
F.atu.load_talks = lambda: _TALKS
_before = {"aaaaaaaaaaa": {"conference": "x", "reason": "LookupError", "detail": "old"},
           "bbbbbbbbbbb": {"conference": "x", "reason": "LookupError", "detail": "old"},
           "ccccccccccc": {"conference": "y", "reason": "LookupError", "detail": "old"}}
F.atu.write_json(F.MISSES, _before)
_tried = []

def _fetch(eg, vid, source, key):
    _tried.append(vid)
    if vid == "aaaaaaaaaaa":
        return [{"start": 0.0, "duration": 1.0, "text": "captions now"}], "en", True, "exact", "supa"
    raise LookupError("still no captions")

F.fetch_one = _fetch
os.environ["SUPADATA_API_KEY"] = "KEY"
_argv = sys.argv
sys.argv = ["fetch_transcripts.py", "--source", "supadata", "--retry-misses", "-c", "x",
            "--min-year", "2026", "--workers", "1"]
with contextlib.redirect_stdout(io.StringIO()):
    F.main()
sys.argv = _argv
_after = json.loads(F.MISSES.read_text())
check("only the selected conference's misses are retried", sorted(_tried) == ["aaaaaaaaaaa", "bbbbbbbbbbb"], _tried)
check("an untouched conference's miss survives the retry", "ccccccccccc" in _after, _after)
check("a retried miss that now has captions leaves the file", "aaaaaaaaaaa" not in _after, _after)
check("a retried miss that still has none stays, with the new verdict",
      _after.get("bbbbbbbbbbb", {}).get("detail") == "still no captions", _after)



# =============================================================================
# S7: --source supadata-generate (Supadata mode=generate, paid per minute).
# Red-first: written against .lh/S7.api.md before the code exists, so every
# call into a new name is guarded — a missing attribute FAILs its checks and
# the rest of the file still runs.
# =============================================================================
import pathlib
from datetime import date

GEN = "supadata-generate"
GF_DEFAULT = "supadata generate failed: "
_saved_env = {k: os.environ.get(k) for k in ("CI", "SUPADATA_API_KEY", "ATU_ENV_FILE")}
os.environ.pop("CI", None)
os.environ["SUPADATA_API_KEY"] = "K"


def _gf():
    return getattr(F, "GENERATE_FAILED", GF_DEFAULT)


def _fresh():
    """A clean module: transcripts, misses and the config dir all in a temp dir."""
    global F
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "transcripts").mkdir()
    F.atu.TRANSCRIPTS = tmp / "transcripts"
    # reload() keeps names the new source does not define: drop the recorder
    # the routing section installs, so a missing route cannot pass as present.
    F.__dict__.pop("_route_supadata_generate", None)
    F = importlib.reload(F)
    F.time.sleep = lambda s: None
    F.time.time = _REAL_TIME
    F.atu.TRANSCRIPTS = tmp / "transcripts"
    F.MISSES = tmp / "transcripts" / "_misses.json"
    F.CONFIG_DIR = tmp / "config"
    F.GEN_JOBS = tmp / "cache" / "supadata-generate-jobs.json"
    F._supadata_off.clear()
    if hasattr(F, "_generate_charged"):
        F._generate_charged.clear()
    urllib.request.urlopen = _REAL_URLOPEN
    return tmp


def _call(fn, *a, **k):
    """(result, exception) — never raises."""
    try:
        return fn(*a, **k), None
    except BaseException as e:      # SystemExit too
        return None, e


def _gen_fetch(script):
    """Serve `script`, run fetch_supadata_generate("VID", "K"): (result, exc, seen)."""
    F._supadata_off.clear()
    if hasattr(F, "_generate_charged"):
        F._generate_charged.clear()
    # A script that expects a submission is a new video: no job of an earlier
    # call may be resumed. A script that starts with a poll keeps the cache.
    if script and "mode=generate" in script[0][0] and hasattr(F, "GEN_JOBS"):
        with contextlib.suppress(OSError):
            pathlib.Path(F.GEN_JOBS).unlink()
    seen = serve(list(script))
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    return res, exc, seen


print("\n-- supadata-generate: unreachable from every other source --")
try:
    _fresh()
    gcalls = []

    def _rec(name, exc=None, timing="exact"):
        def run(*a, **k):
            gcalls.append(name)
            if exc:
                raise exc
            return [{"start": 0.0, "duration": 1.0, "text": "hi"}], "en", True, timing
        return run

    def _routes(yt=None, ytdlp=None, supa=None, kome=None):
        F._route_yta = _rec("yt", yt)
        F._route_ytdlp = _rec("ytdlp", ytdlp)
        F._route_supadata = _rec("supa", supa)
        F._route_kome = _rec("kome", kome, "estimated")
        F._route_supadata_generate = _rec("gen")

    _miss = LookupError("no captions")
    SCENARIOS = {
        "every route succeeds": {},
        "every route misses": dict(yt=_miss, ytdlp=_miss, supa=_miss, kome=_miss),
        "a block, then misses": dict(yt=F.BlockedError("429"), ytdlp=_miss, supa=_miss, kome=_miss),
        "a block everywhere": dict(yt=F.BlockedError("429"), ytdlp=F.BlockedError("429"),
                                   supa=_miss, kome=_miss),
        "an AccountError on supadata": dict(yt=_miss, ytdlp=_miss, supa=F.AccountError("402"), kome=_miss),
    }
    reached = []
    for src in ("auto", "exact", "supadata", "youtube", "ytdlp", "kome"):
        for scen, excs in SCENARIOS.items():
            for egx in (F.Egress("http://a:1"), None):
                for key in ("K", None):
                    gcalls.clear(); F._supadata_off.clear(); _routes(**excs)
                    _call(F.fetch_one, egx, "VID", src, key)
                    if "gen" in gcalls:
                        reached.append((src, scen, egx is not None, key))
        # A retired native route is one more way for a plan to come up empty.
        gcalls.clear(); _routes(); F._supadata_off.append("out of credits")
        _call(F.fetch_one, None, "VID", src, "K")
        if "gen" in gcalls:
            reached.append((src, "native route retired", False, "K"))
        F._supadata_off.clear()
        check(f"--source {src} never calls the generate route", not any(r[0] == src for r in reached),
              [r for r in reached if r[0] == src][:3])

    gcalls.clear(); _routes()
    r, e = _call(F.fetch_one, None, "VID", GEN, "K")
    check("--source supadata-generate calls the generate route alone",
          e is None and gcalls == ["gen"], (gcalls, repr(e)))
    check("and its result is labelled supa-gen", r is not None and r[4] == "supa-gen", r and r[4])
    gcalls.clear(); _routes()
    r, e = _call(F.fetch_one, F.Egress("http://a:1"), "VID", GEN, "K")
    check("an egress on hand changes nothing: still the generate route alone",
          e is None and gcalls == ["gen"], (gcalls, repr(e)))
    gcalls.clear(); _routes(); F._route_supadata_generate = _rec("gen", _miss)
    r, e = _call(F.fetch_one, None, "VID", GEN, "K")
    check("a generate miss is not followed by any other route",
          isinstance(e, LookupError) and gcalls == ["gen"], (gcalls, repr(e)))
    gcalls.clear(); _routes()
    r, e = _call(F.fetch_one, None, "VID", GEN, None)
    check("no key: the generate route is not called", e is not None and gcalls == [], (gcalls, repr(e)))
    check("uses_our_ip(supadata-generate) is False", F.uses_our_ip(GEN) is False)
    check("GEN_ROUTE is 'supa-gen'", getattr(F, "GEN_ROUTE", None) == "supa-gen")
    check("GENERATE is 'supadata-generate'", getattr(F, "GENERATE", None) == GEN)
    check("GENERATE_FAILED is the documented prefix", getattr(F, "GENERATE_FAILED", None) == GF_DEFAULT)
    check("MEMBERS_ONLY matches refresh_report", getattr(F, "MEMBERS_ONLY", None) == "requires channel membership")
    check("GEN_CREDITS_PER_MIN is 2", getattr(F, "GEN_CREDITS_PER_MIN", None) == 2)
    check("GEN_JOB_DEADLINE is an hour", getattr(F, "GEN_JOB_DEADLINE", None) == 3600)

    _out = io.StringIO()
    _argv = sys.argv
    sys.argv = ["fetch_transcripts.py", "--help"]
    with contextlib.redirect_stdout(_out):
        _r, _e = _call(F.main)
    sys.argv = _argv
    check("--source supadata-generate is an argparse choice",
          isinstance(_e, SystemExit) and _e.code == 0 and "supadata-generate" in _out.getvalue(),
          _out.getvalue()[:200])
except Exception as e:
    check("supadata-generate unreachability section runs", False, repr(e))


print("\n-- supadata-generate: main() refuses before any HTTP request --")
_GT = lambda vid, conf="x", dur=1800, year=2026, prio=1: {
    "id": vid, "title": vid, "conference": conf, "priority": prio,
    "duration_min": dur // 60, "duration_s": dur, "year": year}


def _run_main(argv, talks, misses, urlopen):
    """main() against fake talks and a temp _misses.json: (exc, stdout, stderr)."""
    F.atu.load_talks = lambda: talks
    F.atu.write_json(F.MISSES, misses)
    urllib.request.urlopen = urlopen
    out, err = io.StringIO(), io.StringIO()
    saved = sys.argv
    sys.argv = ["fetch_transcripts.py"] + argv
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            _r, e = _call(F.main)
    finally:
        sys.argv = saved
        urllib.request.urlopen = _REAL_URLOPEN
    return e, out.getvalue(), err.getvalue()


def _recording_urlopen():
    reqs = []

    def fake(req, timeout=None):
        reqs.append(req.full_url)
        return Resp(200, {"lang": "en", "content": [{"text": "x", "offset": 0, "duration": 1000}]})
    return reqs, fake


REFUSALS = [
    ("without --limit", ["--source", GEN, "--workers", "1"], {}),
    ("with --limit 0", ["--source", GEN, "--limit", "0", "--workers", "1"], {}),
    ("without SUPADATA_API_KEY", ["--source", GEN, "--limit", "2", "--workers", "1"],
     {"SUPADATA_API_KEY": None}),
    ("with --probe", ["--source", GEN, "--limit", "2", "--probe"], {}),
    ("with CI set", ["--source", GEN, "--limit", "2", "--workers", "1"], {"CI": "true"}),
]
for name, argv, env in REFUSALS:
    try:
        _fresh()
        old = {k: os.environ.get(k) for k in env}
        for k, v in env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        reqs, fake_open = _recording_urlopen()
        try:
            e, out, err = _run_main(argv, [_GT("refuseaaaaa")],
                                    {"refuseaaaaa": {"conference": "x", "reason": "LookupError",
                                                     "detail": "no captions"}}, fake_open)
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
        check(f"refuses {name}: SystemExit, not an argparse rejection of the source",
              isinstance(e, SystemExit) and "invalid choice" not in err, (repr(e), err[-160:]))
        check(f"refuses {name}: no HTTP request", reqs == [], reqs)
        if name == "with --probe":
            check("refuses --probe: no probe was run", "usable route" not in out, out[-200:])
    except Exception as e:
        check(f"refusal {name} section runs", False, repr(e))
os.environ.pop("CI", None)
os.environ["SUPADATA_API_KEY"] = "K"


print("\n-- supadata-generate: select_generate spends only on known misses --")
try:
    _fresh()
    _gfp = _gf()
    _SEL_TALKS = [
        _GT("missaaaaaaa", dur=1200),
        _GT("missbbbbbbb", dur=2400),                       # longer: sorts first
        _GT("nomissaaaaa", dur=3600),                       # no miss entry at all
        _GT("membersaaaa", dur=3000),
        _GT("genfailedaa", dur=1500),
        _GT("ondiskaaaaa", dur=1600),
        _GT("otherconfaa", conf="y", dur=1700),
        _GT("oldyearaaaa", year=2024, dur=1900),
        _GT("lowprioaaaa", prio=3, dur=5000),
        {**_GT("iq-only-on-infoq"), "id": "iq-only-on-infoq"},
    ]
    _m = lambda d: {"conference": "x", "reason": "LookupError", "detail": d}
    _SEL_MISSES = {
        "missaaaaaaa": _m("supadata: no timed transcript for this video"),
        "missbbbbbbb": _m("kome: HTTP 404"),
        "membersaaaa": _m("goto: this talk requires channel membership"),
        "genfailedaa": _m(_gfp + "job failed (no speech detected)"),
        "ondiskaaaaa": _m("no captions"),
        "otherconfaa": _m("no captions"),
        "oldyearaaaa": _m("no captions"),
        "lowprioaaaa": _m("no captions"),
        "iq-only-on-infoq": _m("no captions"),
    }
    F.atu.write_json(F.atu.transcript_path("ondiskaaaaa"), {"segments": []})

    def gsel(**kw):
        a = types.SimpleNamespace(only=[], priority=None, min_duration=0, year=None, min_year=None,
                                  include_unknown_year=False, retry_misses=False, source=GEN)
        a.__dict__.update(kw)
        r, e = _call(lambda *a: F.select_generate(*a), _SEL_TALKS, a, dict(_SEL_MISSES))
        return [t["id"] for t in r] if e is None else repr(e)

    base = gsel()
    check("select_generate: only misses, in select()'s order",
          base == ["missbbbbbbb", "oldyearaaaa", "otherconfaa", "missaaaaaaa", "lowprioaaaa"], base)
    check("select_generate: a talk with no miss entry is never selected",
          isinstance(base, list) and "nomissaaaaa" not in base, base)
    check("select_generate: a members-only miss is skipped",
          isinstance(base, list) and "membersaaaa" not in base, base)
    check("select_generate: a failed generate is not re-charged by default",
          isinstance(base, list) and "genfailedaa" not in base, base)
    rm = gsel(retry_misses=True)
    check("select_generate: --retry-misses re-selects a failed generate",
          isinstance(rm, list) and "genfailedaa" in rm, rm)
    check("select_generate: --retry-misses still skips members-only and non-misses",
          isinstance(rm, list) and "membersaaaa" not in rm and "nomissaaaaa" not in rm, rm)
    check("select_generate: a transcript on disk is skipped",
          isinstance(base, list) and "ondiskaaaaa" not in base and "ondiskaaaaa" not in rm, (base, rm))
    check("select_generate: an InfoQ-only id is skipped",
          isinstance(base, list) and not any(i.startswith("iq-") for i in base), base)
    check("select_generate: the conference filter",
          gsel(only=["y"]) == ["otherconfaa"], gsel(only=["y"]))
    check("select_generate: the year filter",
          gsel(min_year=2026) == ["missbbbbbbb", "otherconfaa", "missaaaaaaa", "lowprioaaaa"],
          gsel(min_year=2026))
    check("select_generate: --year", gsel(year=[2024]) == ["oldyearaaaa"], gsel(year=[2024]))
    check("select_generate: the priority filter, then select()'s sort",
          gsel(priority=1) == ["missbbbbbbb", "oldyearaaaa", "otherconfaa", "missaaaaaaa"],
          gsel(priority=1))
    check("select_generate: --min-duration",
          gsel(min_duration=30) == ["missbbbbbbb", "oldyearaaaa", "lowprioaaaa"], gsel(min_duration=30))
except Exception as e:
    check("select_generate section runs", False, repr(e))


print("\n-- supadata-generate: request shape, sync and async answers --")
try:
    _fresh()
    res, e, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": [
        {"text": "Never gonna", "offset": 18400, "duration": 2040, "lang": "en"},
        {"text": "  give you   up ", "offset": 20440, "duration": 100, "lang": "en"},
        {"text": "", "offset": 21000, "duration": 900}]}))])
    check("generate: asks for mode=generate", bool(seen) and "mode=generate" in seen[0], seen)
    check("generate: sends no lang (generate ignores it)", bool(seen) and "lang=" not in seen[0], seen)
    check("generate: the watch url is encoded", bool(seen) and "watch%3Fv%3DVID" in seen[0], seen)
    check("generate: one request for a sync answer", len(seen) == 1, seen)
    segs, lang, timing = res if e is None else ([], None, None)
    check("generate: ms -> seconds, like the native route",
          segs[:2] == [{"start": 18.4, "duration": 2.04, "text": "Never gonna"},
                       {"start": 20.44, "duration": 0.5, "text": "give you up"}] and len(segs) == 2,
          (segs, repr(e)))
    check("generate: per-segment offsets are 'exact' timing", timing == "exact", timing)
    check("generate: the language is the response's", lang == "en", lang)
    check("generate: a 200 is recorded as charged",
          list(getattr(F, "_generate_charged", [])) == ["VID"], getattr(F, "_generate_charged", None))

    res, e, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "de", "content": [
        {"text": "hallo", "offset": 0, "duration": 1000}]}))])
    check("generate: a non-English answer is filed as such", e is None and res[1] == "de", (res, repr(e)))
    res, e, seen = _gen_fetch([("mode=generate", Resp(200, {"content": [
        {"text": "hello", "offset": 0, "duration": 1000}]}))])
    check("generate: no language named -> 'und', never a guessed 'en'",
          e is None and F.named_lang(res[1]) == "und", (res, repr(e)))

    res, e, seen = _gen_fetch([
        ("mode=generate", Resp(202, {"jobId": "job-g"})),
        ("transcript/job-g", Resp(200, {"status": "queued"})),
        ("transcript/job-g", Resp(200, {"status": "active"})),
        ("transcript/job-g", Resp(200, {"status": "completed", "lang": "fr",
                                        "content": [{"text": "bonjour", "offset": 1500, "duration": 700}]})),
    ])
    check("generate: a 202 job is polled to completion", e is None and len(seen) == 4, (seen, repr(e)))
    check("generate: the job's segments and language come back",
          e is None and res[0] == [{"start": 1.5, "duration": 0.7, "text": "bonjour"}]
          and res[1] == "fr" and res[2] == "exact", (res, repr(e)))
    check("generate: a 202 job is recorded as charged",
          list(getattr(F, "_generate_charged", [])) == ["VID"], getattr(F, "_generate_charged", None))

    _words = " ".join(f"w{i}" for i in range(60))
    res, e, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": _words}))])
    check("generate: plain-text content is accepted, not refused", e is None, repr(e))
    if e is None:
        segs, lang, timing = res
        check("generate: plain text is labelled 'estimated'", timing == "estimated", timing)
        # One long line, as an untimed transcript arrives: it must still be cut
        # into ~25-word segments, not filed as a single talk-long segment.
        check("generate: plain text becomes ~25-word segments, even on one line",
              len(segs) >= 2 and all({"start", "duration", "text"} <= set(s) for s in segs), segs[:2])
        check("generate: no word lost from the plain text",
              " ".join(s["text"] for s in segs).split() == _words.split())
        check("generate: plain text keeps the response's language", lang == "en", lang)
    else:
        for n in ("plain text is labelled 'estimated'", "plain text becomes ~25-word segments, even on one line",
                  "no word lost from the plain text", "plain text keeps the response's language"):
            check("generate: " + n, False, repr(e))
    check("generate: plain text is charged too",
          list(getattr(F, "_generate_charged", [])) == ["VID"], getattr(F, "_generate_charged", None))

    F._supadata_off.clear()
    serve([("mode=generate", Resp(200, {"lang": "en", "content": [{"text": "x", "offset": 0, "duration": 1000}]}))])
    r, e = _call(lambda: F._route_supadata_generate("K", "VID"))
    check("_route_supadata_generate returns (segments, lang, True, timing)",
          e is None and len(r) == 4 and r[1] == "en" and r[2] is True and r[3] == "exact", (r, repr(e)))
except Exception as e:
    check("generate request-shape section runs", False, repr(e))


print("\n-- supadata-generate: the four failure classes --")
try:
    _fresh()

    def verdict(name, script):
        res, e, seen = _gen_fetch(script)
        check(f"generate: {name} is a LookupError", isinstance(e, LookupError), repr(e))
        check(f"generate: {name} says '{GF_DEFAULT.strip()}'",
              e is not None and str(e).startswith(_gf()) and str(e).startswith(GF_DEFAULT), str(e))
        check(f"generate: {name} is about the video", isinstance(e, LookupError) and F.about_the_video(e),
              repr(e))
        check(f"generate: {name} leaves the route on", isinstance(e, LookupError) and not F._supadata_off,
              (repr(e), F._supadata_off))
        return seen

    verdict("a failed job", [("mode=generate", Resp(202, {"jobId": "j-f"})),
                             ("transcript/j-f", Resp(200, {"status": "failed", "error": "no audio"}))])
    check("generate: a failed job was still charged",
          list(getattr(F, "_generate_charged", [])) == ["VID"], getattr(F, "_generate_charged", None))
    verdict("HTTP 404", [("mode=generate", http(404, b'{"error":"video-not-found"}'))])
    check("generate: a 404 is not recorded as charged",
          list(getattr(F, "_generate_charged", ["?"])) == [], getattr(F, "_generate_charged", None))
    verdict("HTTP 403", [("mode=generate", http(403, b'{"error":"forbidden"}'))])
    verdict("a 206", [("mode=generate", Resp(206, {"content": None}))])
    verdict("an empty content list", [("mode=generate", Resp(200, {"lang": "en", "content": []}))])
    verdict("missing content", [("mode=generate", Resp(200, {"lang": "en"}))])

    for code in (401, 402):
        res, e, seen = _gen_fetch([("mode=generate", http(code))])
        check(f"generate: {code} is an AccountError", isinstance(e, F.AccountError), repr(e))
        check(f"generate: {code} is not about the video", e is not None and not F.about_the_video(e), repr(e))
        check(f"generate: {code} is not an IP block", e is not None and not F.is_block(e), repr(e))
        check(f"generate: {code} retires the route", bool(F._supadata_off), F._supadata_off)
        check(f"generate: off_ip_sources is False after {code}", F.off_ip_sources(GEN, "K") is False)
        reqs, fake_open = _recording_urlopen()
        urllib.request.urlopen = fake_open
        r, e2 = _call(F.fetch_one, None, "VID", GEN, "K")
        urllib.request.urlopen = _REAL_URLOPEN
        check(f"generate: after {code} fetch_one raises without a request",
              e2 is not None and reqs == [], (reqs, repr(e2)))
    F._supadata_off.clear()
    check("off_ip_sources(supadata-generate) with a key and the route on", F.off_ip_sources(GEN, "K") is True)
    check("off_ip_sources(supadata-generate) without a key", F.off_ip_sources(GEN, None) is False)

    res, e, seen = _gen_fetch([("mode=generate", http(500))] * 4)
    check("generate: 5xx x4 is a TransientError", isinstance(e, F.TransientError), repr(e))
    check("generate: 5xx x4 is not a miss", e is not None and not F.about_the_video(e), repr(e))
    check("generate: 5xx x4 leaves the route on", isinstance(e, F.TransientError) and not F._supadata_off,
          (repr(e), F._supadata_off))
    res, e, seen = _gen_fetch([("mode=generate", http(429))] * 4)
    check("generate: 429 x4 is RateLimited", isinstance(e, F.RateLimited), repr(e))
    check("generate: 429 x4 is not a miss", e is not None and not F.about_the_video(e), repr(e))
    check("generate: 429 x4 leaves the route on", isinstance(e, F.RateLimited) and not F._supadata_off,
          (repr(e), F._supadata_off))
    res, e, seen = _gen_fetch([("mode=generate", urllib.error.URLError("connection reset"))] * 4)
    check("generate: a dropped connection is transient, not a miss",
          isinstance(e, F.TransientError) and not F.about_the_video(e), repr(e))

    _clock = [1000.0]
    F.time.time = lambda: _clock[0]
    F.time.sleep = lambda s: _clock.__setitem__(0, _clock[0] + 300)    # 5 min a poll
    try:
        res, e, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "j-slow"}))]
                                  + [("transcript/j-slow", Resp(200, {"status": "active"}))] * 60)
    finally:
        F.time.time, F.time.sleep = _REAL_TIME, (lambda s: None)
    check("generate: a job past GEN_JOB_DEADLINE is a TransientError",
          isinstance(e, F.TransientError), repr(e))
    check("generate: a stalled job is not a miss", e is not None and not F.about_the_video(e), repr(e))
    check("generate: polled past the native route's 15 minutes", _clock[0] - 1000.0 > 900, _clock[0] - 1000.0)
    check("generate: gave up within the hour (+ one poll)",
          isinstance(e, F.TransientError) and _clock[0] - 1000.0 <= 3600 + 600, _clock[0] - 1000.0)
    check("generate: a stalled job was still charged",
          list(getattr(F, "_generate_charged", [])) == ["VID"], getattr(F, "_generate_charged", None))
except Exception as e:
    check("generate failure-class section runs", False, repr(e))
finally:
    F.time.time, F.time.sleep = _REAL_TIME, (lambda s: None)
    urllib.request.urlopen = _REAL_URLOPEN


print("\n-- supadata-generate: the credits ledger --")
try:
    _tmpc = _fresh()
    F.CONFIG_DIR = _tmpc / "nested" / "config"          # does not exist yet
    gc = lambda d: _call(lambda *a: F.generate_credits(*a), d)[0]
    check("generate_credits(1800) == 60", gc(1800) == 60, gc(1800))
    check("generate_credits(61) == 4 (a started minute is a minute)", gc(61) == 4, gc(61))
    check("generate_credits(60) == 2", gc(60) == 2, gc(60))
    check("generate_credits(0) == 2 (at least a minute)", gc(0) == 2, gc(0))
    check("generate_credits(None) == 2", gc(None) == 2, gc(None))
    lp, e = _call(lambda *a: F.ledger_path(*a), date(2026, 12, 9))
    check("ledger_path names the month", lp == F.CONFIG_DIR / "credits-2026-12.log", (lp, repr(e)))
    lp_today, e = _call(lambda *a: F.ledger_path(*a))
    check("ledger_path defaults to this month",
          lp_today == F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log", (lp_today, repr(e)))
    p1, e = _call(lambda *a: F.record_spend(*a), 10, date(2026, 12, 9))
    _ledger = F.CONFIG_DIR / "credits-2026-12.log"
    check("record_spend creates the directory and returns the path", p1 == _ledger and _ledger.exists(),
          (p1, repr(e)))
    check("record_spend writes 'YYYY-MM-DD N'",
          _ledger.exists() and _ledger.read_text() == "2026-12-09 10\n",
          _ledger.read_text() if _ledger.exists() else None)
    _call(lambda *a: F.record_spend(*a), 4, date(2026, 12, 9))
    check("a second record_spend appends, keeping the first line",
          _ledger.exists() and _ledger.read_text() == "2026-12-09 10\n2026-12-09 4\n",
          _ledger.read_text() if _ledger.exists() else None)
    p0, e = _call(lambda *a: F.record_spend(*a), 0, date(2026, 11, 3))
    check("record_spend(0) writes nothing and returns None",
          e is None and p0 is None and not (F.CONFIG_DIR / "credits-2026-11.log").exists(), (p0, repr(e)))
    check("record_spend(0) leaves an existing ledger alone",
          _ledger.read_text() == "2026-12-09 10\n2026-12-09 4\n" if _ledger.exists() else False)

    # CONFIG_DIR follows $ATU_ENV_FILE, as refresh_local.sh sets it. Read only.
    os.environ["ATU_ENV_FILE"] = str(_tmpc / "elsewhere" / "env")
    F = importlib.reload(F)
    check("CONFIG_DIR is $ATU_ENV_FILE's directory",
          getattr(F, "CONFIG_DIR", None) == _tmpc / "elsewhere", getattr(F, "CONFIG_DIR", None))
    os.environ.pop("ATU_ENV_FILE", None)
    F = importlib.reload(F)
    check("CONFIG_DIR defaults to ~/.config/ai-talks-universe",
          getattr(F, "CONFIG_DIR", None) == pathlib.Path.home() / ".config" / "ai-talks-universe",
          getattr(F, "CONFIG_DIR", None))
except Exception as e:
    check("ledger section runs", False, repr(e))
finally:
    if _saved_env["ATU_ENV_FILE"] is None:
        os.environ.pop("ATU_ENV_FILE", None)
    else:
        os.environ["ATU_ENV_FILE"] = _saved_env["ATU_ENV_FILE"]


print("\n-- supadata-generate: end to end through main() --")
_E2E_TALKS = [_GT("genokaaaaaa", dur=1800), _GT("genfailaaaa", dur=61),
              _GT("genmembersx", dur=3000), _GT("gennomissxx", dur=4000),
              _GT("genoldyearx", dur=2000, year=2025)]
_old = lambda d: {"conference": "x", "reason": "LookupError", "detail": d}
_MEMBERS = _old("yt-dlp: ERROR: this video requires channel membership")
_E2E_MISSES = {"genokaaaaaa": _old("supadata: no timed transcript for this video"),
               "genfailaaaa": _old("kome: HTTP 404"),
               "genmembersx": _MEMBERS,
               "genoldyearx": _old("no captions")}


def _e2e_urlopen(reqs, refuse=None):
    def fake(req, timeout=None):
        url = req.full_url
        reqs.append(url)
        assert req.get_header("X-api-key") == "K", req.headers
        if refuse:
            raise http(refuse)
        if "transcript/job-fail" in url:
            return Resp(200, {"status": "failed", "error": "no speech detected"})
        if "genokaaaaaa" in url:
            return Resp(200, {"lang": "de", "content": [
                {"text": "guten tag", "offset": 0, "duration": 1500},
                {"text": "und willkommen", "offset": 1500, "duration": 2000}]})
        if "genfailaaaa" in url:
            return Resp(202, {"jobId": "job-fail"})
        raise http(404, b'{"error":"unexpected request in test"}')
    return fake


_ARGV = ["--source", GEN, "--workers", "1", "--min-year", "2026"]
try:
    _tmpe = _fresh()
    reqs = []
    e, out, err = _run_main(_ARGV + ["--limit", "2"], _E2E_TALKS, _E2E_MISSES, _e2e_urlopen(reqs))
    check("e2e: the run completes", e is None or (isinstance(e, SystemExit) and e.code in (0, None)),
          (repr(e), err[-200:]))
    _ok = F.atu.transcript_path("genokaaaaaa")
    rec = json.loads(_ok.read_text()) if _ok.exists() else {}
    check("e2e: the generated transcript is on disk", _ok.exists())
    check("e2e: source is supa-gen", rec.get("source") == "supa-gen", rec.get("source"))
    check("e2e: auto_generated is true", rec.get("auto_generated") is True, rec.get("auto_generated"))
    check("e2e: timing is exact", rec.get("timing") == "exact", rec.get("timing"))
    check("e2e: language is the response's", rec.get("language") == "de", rec.get("language"))
    check("e2e: segments in seconds", rec.get("segments", [{}])[-1:] == [
        {"start": 1.5, "duration": 2.0, "text": "und willkommen"}], rec.get("segments"))
    after = json.loads(F.MISSES.read_text()) if F.MISSES.exists() else {}
    check("e2e: the failed generate is a miss with the generate prefix",
          after.get("genfailaaaa", {}).get("detail", "").startswith(GF_DEFAULT), after.get("genfailaaaa"))
    check("e2e: the fetched talk left _misses.json", "genokaaaaaa" not in after, list(after))
    check("e2e: the members-only miss is untouched", after.get("genmembersx") == _MEMBERS, after.get("genmembersx"))
    check("e2e: the off-year miss is untouched", after.get("genoldyearx") == _E2E_MISSES["genoldyearx"])
    check("e2e: no miss is invented for a talk never sent", "gennomissxx" not in after, list(after))
    check("e2e: the members-only talk was never requested", not any("genmembersx" in u for u in reqs), reqs)
    check("e2e: a talk without a miss was never requested", not any("gennomissxx" in u for u in reqs), reqs)
    check("e2e: an off-year miss was never requested", not any("genoldyearx" in u for u in reqs), reqs)
    check("e2e: every request was mode=generate or a job poll",
          bool(reqs) and all("mode=generate" in u or "transcript/job-" in u for u in reqs), reqs)
    _today = date.today()
    _led = F.CONFIG_DIR / f"credits-{_today:%Y-%m}.log"
    check("e2e: the ledger gets one line for the run, 60 + 4 credits",
          _led.exists() and _led.read_text() == f"{_today:%Y-%m-%d} 64\n",
          _led.read_text() if _led.exists() else "no ledger")
    check("e2e: the spend is printed", "64" in out, out[-300:])

    # --limit 1: one talk, the first in select()'s order (longest).
    _fresh()
    reqs1 = []
    e, out, err = _run_main(_ARGV + ["--limit", "1"], _E2E_TALKS, _E2E_MISSES, _e2e_urlopen(reqs1))
    _vids = {v for v in ("genokaaaaaa", "genfailaaaa", "genmembersx", "gennomissxx", "genoldyearx")
             if any(v in u for u in reqs1)}
    check("e2e: --limit 1 attempts exactly one talk", _vids == {"genokaaaaaa"}, reqs1)
    _led = F.CONFIG_DIR / f"credits-{_today:%Y-%m}.log"
    check("e2e: --limit 1 charges that one talk",
          _led.exists() and _led.read_text() == f"{_today:%Y-%m-%d} 60\n",
          _led.read_text() if _led.exists() else "no ledger")

    # 402: the account, not the video — no miss, no spend.
    _fresh()
    reqs2 = []
    e, out, err = _run_main(_ARGV + ["--limit", "2"], _E2E_TALKS, _E2E_MISSES, _e2e_urlopen(reqs2, refuse=402))
    after = json.loads(F.MISSES.read_text()) if F.MISSES.exists() else {}
    check("e2e 402: the source was accepted and a request was made",
          "invalid choice" not in err and len(reqs2) >= 1, (reqs2, err[-160:]))
    check("e2e 402: no miss recorded or rewritten", after == _E2E_MISSES, after)
    check("e2e 402: one request, then the route is retired", len(reqs2) == 1, reqs2)
    _led = F.CONFIG_DIR / f"credits-{_today:%Y-%m}.log"
    check("e2e 402: nothing charged, no ledger line", not _led.exists() or _led.read_text() == "",
          _led.read_text() if _led.exists() else None)
except Exception as e:
    check("end-to-end section runs", False, repr(e))
finally:
    urllib.request.urlopen = _REAL_URLOPEN
    for _k, _v in _saved_env.items():
        if _v is None:
            os.environ.pop(_k, None)
        else:
            os.environ[_k] = _v



# =============================================================================
# S7 repair (review discussion .lh/S7/discuss-20261209T233314, F1-F10): money
# and labels on the generate route. Written red, before the fixes.
# =============================================================================
import http.client as _httpc


class HResp(Resp):
    """A response that carries headers (x-billable-requests)."""
    def __init__(self, status, body, headers=None):
        super().__init__(status, body)
        self.headers = dict(headers or {})


class TruncResp(Resp):
    """The connection closed before the advertised body length."""
    def read(self):
        raise _httpc.IncompleteRead(b'{"status":', 40)


def _sec(name, fn):
    # GitHub Actions exports CI=true, and the e2e section's finally restores
    # it; a generate main() must run without it here.
    os.environ.pop("CI", None)
    try:
        fn()
    except Exception as e:
        check(f"{name} runs", False, repr(e))
    finally:
        urllib.request.urlopen = _REAL_URLOPEN
        F.time.time, F.time.sleep = _REAL_TIME, (lambda s: None)
        os.environ.pop("CI", None)


print("\n-- generate repair F1: the supplier's billing header is the floor of the ledger --")
def _f1():
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", HResp(200, {"lang": "en", "content": [
        {"text": "a", "offset": 0, "duration": 1000}]}, {"x-billable-requests": "90"}))])
    check("F1: the reported charge is kept per video",
          dict(getattr(F, "_generate_charged", {}) or {}) == {"VID": 90}
          if isinstance(getattr(F, "_generate_charged", None), dict) else False,
          getattr(F, "_generate_charged", None))
    for hdr, want in (("90", 90), ("10", 60)):
        _fresh()
        talks = [_GT("billaaaaaaa", dur=1800)]
        misses = {"billaaaaaaa": {"conference": "x", "reason": "LookupError", "detail": "no captions"}}
        def fake(req, timeout=None, hdr=hdr):
            return HResp(200, {"lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]},
                         {"x-billable-requests": hdr})
        e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, misses, fake)
        led = F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log"
        got = led.read_text() if led.exists() else "no ledger"
        check(f"F1: header {hdr} on a 30-min talk → ledger {want} (the larger of the two)",
              got == f"{date.today():%Y-%m-%d} {want}\n", got)
    _fresh()
    a = argparse.Namespace(only=[], priority=None, min_duration=0, year=None, min_year=2026,
                           include_unknown_year=False, retry_misses=False)
    talks = [dict(_GT("nodurationx"), duration_s=None, duration_min=None),
             _GT("zerodurxxxx", dur=0), _GT("withdurxxxx", dur=600)]
    misses = {t["id"]: {"conference": "x", "reason": "LookupError", "detail": "no captions"} for t in talks}
    got = [t["id"] for t in F.select_generate(talks, a, misses)]
    check("F1: a miss with an unknown duration has an unknown cost and is not selected",
          got == ["withdurxxxx"], got)
_sec("F1", _f1)


print("\n-- generate repair F2/F7: a paid submission is never sent twice --")
def _f2():
    for name, out in (("a timeout", TimeoutError("read timed out")),
                      ("an unreadable body", TruncResp(200, {})),
                      ("a dropped connection", ConnectionResetError("reset"))):
        _fresh()
        seen = []
        def fake(req, timeout=None, out=out):
            seen.append(req.full_url)
            if isinstance(out, Exception):
                raise out
            return out
        urllib.request.urlopen = fake
        res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
        check(f"F2: {name} after submitting is not resent", len(seen) == 1, seen)
        check(f"F2: {name} after submitting is transient, not a miss",
              isinstance(exc, F.TransientError), repr(exc))
        check(f"F2: {name} after submitting may have been charged: it is counted",
              "VID" in (getattr(F, "_generate_charged", None) or {}), getattr(F, "_generate_charged", None))
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", http(500)), ("mode=generate", Resp(200, {
        "lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]}))])
    check("F2: a 5xx (not charged) is still retried", exc is None and len(seen) == 2, (repr(exc), seen))
    _fresh()
    F._supadata_off.clear()
    urllib.request.urlopen = lambda req, timeout=None: TruncResp(200, {})
    res, exc = _call(lambda: F._supadata_get("https://api.supadata.ai/v1/transcript?x=1", "K"))
    check("F7: a truncated body on the native route is transient, not a miss",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-t"}))]
                                + [("transcript/job-t", TruncResp(200, {}))] * 4)
    check("F7: a truncated poll is transient, not a miss",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
_sec("F2/F7", _f2)


print("\n-- generate repair F3/F6: an accepted job survives the run --")
def _f3():
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-9"}))]
                                + [("transcript/job-9", http(503))] * 4)
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("F3: the job id is cached before polling", jobs.get("VID", {}).get("jobId") == "job-9", jobs)
    check("F3: a failing poll leaves the talk retryable", isinstance(exc, F.TransientError), repr(exc))
    res, exc, seen = _gen_fetch([("transcript/job-9", Resp(200, {"status": "completed", "lang": "en",
        "content": [{"text": "a", "offset": 0, "duration": 1000}]}))])
    check("F3: a rerun resumes the cached job, no second submission",
          exc is None and not any("mode=generate" in u for u in seen), (repr(exc), seen))
    check("F3: resuming charges nothing again", "VID" not in (getattr(F, "_generate_charged", None) or {}),
          getattr(F, "_generate_charged", None))
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    # Gate review of 934dd4fad: the id is dropped by run_generate once the
    # outcome is on disk, not by the fetch (a save failure would lose it).
    check("F3: a finished job stays cached until its outcome is saved", jobs.get("VID", {}).get("jobId") == "job-9", jobs)
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-404"})),
                                 ("transcript/job-404", http(404, b'{"error":"not-found"}'))])
    check("F6: a poll 404 is about the job, not the video: transient",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("F6: the lost job leaves the cache, so a rerun submits again", "VID" not in jobs, jobs)
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-f"})),
                                 ("transcript/job-f", Resp(200, {"status": "failed", "error": "x"}))])
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("F3: a failed job stays cached until its miss is saved",
          jobs.get("VID", {}).get("jobId") == "job-f" and isinstance(exc, LookupError), (jobs, repr(exc)))
_sec("F3/F6", _f3)


print("\n-- generate repair F4/F5: timing is exact only when every segment has one --")
def _f4():
    _fresh()
    for name, content in (("no offsets", [{"text": "first"}, {"text": "second"}]),
                          ("one offset missing", [{"text": "first", "offset": 0, "duration": 900},
                                                  {"text": "second"}])):
        res, exc, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": content}))])
        check(f"F4: {name} → estimated", exc is None and res and res[2] == "estimated", (repr(exc), res))
        check(f"F4: {name} keeps every word",
              exc is None and res and " ".join(x["text"] for x in res[0]).split() == ["first", "second"],
              res and res[0])
    _fresh()
    F._supadata_off.clear()
    serve([("mode=generate", Resp(200, {"lang": "en", "content": " ".join(["w"] * 4500)}))])
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K", 1800))
    last = res[0][-1] if res and res[0] else {}
    check("F5: untimed text is spread over the known runtime",
          exc is None and res[2] == "estimated" and last.get("start", 1e9) < 1800, (repr(exc), last))
_sec("F4/F5", _f4)


print("\n-- generate repair F8: at least a second between requests --")
def _f8():
    _fresh()
    clock = [1000.0]
    F.time.time = lambda: clock[0]
    F.time.sleep = lambda s: clock.__setitem__(0, clock[0] + max(0.0, s))
    stamps = []
    def fake(req, timeout=None):
        stamps.append(clock[0])
        if "transcript/job-p" in req.full_url:
            return Resp(200, {"status": "completed", "lang": "en",
                              "content": [{"text": "a", "offset": 0, "duration": 1000}]})
        if "VID2" in req.full_url:
            return Resp(202, {"jobId": "job-p"})
        return Resp(200, {"lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]})
    urllib.request.urlopen = fake
    for v in ("VID1", "VID2", "VID3"):
        _call(lambda v=v: F.fetch_supadata_generate(v, "K"))
    gaps = [b - a for a, b in zip(stamps, stamps[1:])]
    check("F8: every request starts ≥1 s after the one before", len(stamps) >= 4 and min(gaps) >= 1.0,
          (stamps, gaps))
_sec("F8", _f8)


print("\n-- generate repair F9: the ledger is written even if _misses.json is not --")
def _f9():
    _fresh()
    talks = [_GT("ledgeraaaaa", dur=600)]
    misses = {"ledgeraaaaa": {"conference": "x", "reason": "LookupError", "detail": "no captions"}}
    def boom(*a, **k):
        raise OSError("disk full")
    real = F.save_misses
    F.save_misses = boom
    try:
        e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, misses,
                                lambda req, timeout=None: Resp(200, {"lang": "en", "content": [
                                    {"text": "a", "offset": 0, "duration": 1000}]}))
    finally:
        F.save_misses = real
    led = F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log"
    got = led.read_text() if led.exists() else "no ledger"
    check("F9: the spend reaches the ledger", got == f"{date.today():%Y-%m-%d} 20\n", got)
    check("F9: the miss-file error still surfaces", isinstance(e, OSError), repr(e))
_sec("F9", _f9)


print("\n-- generate repair F10: an empty CI variable still refuses --")
def _f10():
    _fresh()
    reqs = []
    os.environ["CI"] = ""
    def fake(req, timeout=None):
        reqs.append(req.full_url)
        return Resp(200, {})
    e, out, err = _run_main(_ARGV + ["--limit", "1"], [_GT("ciemptyaaaa", dur=600)],
                            {"ciemptyaaaa": {"conference": "x", "reason": "LookupError", "detail": "x"}}, fake)
    check("F10: CI= (empty) refuses before any request", isinstance(e, SystemExit) and not reqs, (repr(e), reqs))
_sec("F10", _f10)



# =============================================================================
# S7 repair 2 (round 2 of the discussion: F1, F4, F7, F8 residuals, N1-N4).
# =============================================================================
import socket


class TruncAfterHeaders(HResp):
    def read(self):
        raise _httpc.IncompleteRead(b'{"lang":', 40)


def _trunc_http(code):
    e = urllib.error.HTTPError("u", code, "err", {}, io.BytesIO(b""))
    def bad(*a, **k):
        raise _httpc.IncompleteRead(b'{"err', 40)
    e.read = bad
    return e


print("\n-- generate repair 2: billing header, offsets, truncated error bodies --")
def _r2a():
    _fresh()
    seen = []
    def fake(req, timeout=None):
        seen.append(req.full_url)
        return TruncAfterHeaders(200, {}, {"x-billable-requests": "90"})
    urllib.request.urlopen = fake
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("F1r: a header read before a truncated body is still recorded",
          (getattr(F, "_generate_charged", None) or {}).get("VID") == 90, getattr(F, "_generate_charged", None))
    _fresh()
    for name, content in (("a boolean offset", [{"text": "a", "offset": False, "duration": 900},
                                                {"text": "b", "offset": 900, "duration": 900}]),
                          ("a negative offset", [{"text": "a", "offset": -5, "duration": 900},
                                                 {"text": "b", "offset": 900, "duration": 900}])):
        res, exc, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": content}))])
        check(f"F4r: {name} is not a measured timing", exc is None and res and res[2] == "estimated",
              (repr(exc), res))
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-tb"}))]
                                + [("transcript/job-tb", _trunc_http(404))])
    check("F7r: a poll 404 whose body is cut off is transient, not a miss",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", _trunc_http(403))])
    check("F7r: a submission 403 whose body is cut off is still the video's verdict",
          isinstance(exc, LookupError) and str(exc).startswith(F.GENERATE_FAILED), repr(exc))
_sec("repair 2a", _r2a)


print("\n-- generate repair 2: poll retries are paced too --")
def _r2b():
    _fresh()
    clock = [5000.0]
    F.time.time = lambda: clock[0]
    F.time.sleep = lambda s: clock.__setitem__(0, clock[0] + max(0.0, s))
    stamps = []
    polls = [0]
    def fake(req, timeout=None):
        stamps.append(clock[0])
        if "transcript/job-r" in req.full_url:
            polls[0] += 1
            if polls[0] < 3:
                raise http(503)
            return Resp(200, {"status": "completed", "lang": "en",
                              "content": [{"text": "a", "offset": 0, "duration": 1000}]})
        return Resp(202, {"jobId": "job-r"})
    urllib.request.urlopen = fake
    # A sleep stub that never advances the clock would let retries land at the
    # same instant; this one advances it, so only the pacing itself is tested:
    # make the backoff sleep zero-length.
    _real_uniform = F.random.uniform
    F.random.uniform = lambda a, b: 0.0
    try:
        _call(lambda: F.fetch_supadata_generate("VID", "K"))
    finally:
        F.random.uniform = _real_uniform
    gaps = [b - a for a, b in zip(stamps, stamps[1:])]
    check("F8r: every poll attempt, retries included, goes through the pacer",
          getattr(F, "_gen_paced", 0) >= len(stamps) and len(stamps) >= 4,
          (getattr(F, "_gen_paced", None), stamps, gaps))
_sec("repair 2b", _r2b)


print("\n-- generate repair 2: the job cache is written atomically, and its failure costs nothing --")
def _r2c():
    _fresh()
    replaced = []
    real_replace = F.os.replace
    F.os.replace = lambda a, b: (replaced.append((str(a), str(b))), real_replace(a, b))[1]
    try:
        F._gen_job_set("VID", "job-x")
    finally:
        F.os.replace = real_replace
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("N1: the cache is replaced whole (temp file + os.replace), never truncated in place",
          replaced and replaced[-1][1] == str(F.GEN_JOBS) and jobs.get("VID", {}).get("jobId") == "job-x",
          (replaced, jobs))
    _fresh()
    F.GEN_JOBS.parent.mkdir(parents=True, exist_ok=True)
    F.GEN_JOBS.write_text("not json")          # a cache nobody can read
    F.GEN_JOBS = F.GEN_JOBS.parent / "blocker" / "jobs.json"
    (F.GEN_JOBS.parent.parent / "blocker").write_text("a file where the directory should be")
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": "job-n2"})),
                                 ("transcript/job-n2", Resp(200, {"status": "completed", "lang": "en",
                                  "content": [{"text": "a", "offset": 0, "duration": 1000}]}))])
    check("N2: an unwritable job cache does not stop the paid job being polled",
          exc is None and res and res[2] == "exact", (repr(exc), seen))
    _fresh()
    seen = []
    def dns(req, timeout=None):
        seen.append(req.full_url)
        if len(seen) == 1:
            raise urllib.error.URLError(socket.gaierror(-3, "Temporary failure in name resolution"))
        return Resp(200, {"lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]})
    urllib.request.urlopen = dns
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("N3: a DNS failure never reached Supadata: retried", exc is None and len(seen) == 2, (repr(exc), seen))
    _fresh()
    urllib.request.urlopen = lambda req, timeout=None: (_ for _ in ()).throw(
        urllib.error.URLError(ConnectionRefusedError(111, "refused")))
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("N3: a refused connection is not counted as charged",
          isinstance(exc, F.TransientError) and "VID" not in (F._generate_charged or {}),
          (repr(exc), F._generate_charged))
_sec("repair 2c", _r2c)


print("\n-- generate repair 2: a ledger failure still saves the misses --")
def _r2d():
    _fresh()
    talks = [_GT("ledgerfailx", dur=600)]
    misses = {"ledgerfailx": {"conference": "x", "reason": "LookupError", "detail": "no captions"}}
    real = F.record_spend
    def boom(*a, **k):
        raise PermissionError("config dir read-only")
    F.record_spend = boom
    def fake(req, timeout=None):
        if "transcript/job-l" in req.full_url:
            return Resp(200, {"status": "failed", "error": "no speech"})
        return Resp(202, {"jobId": "job-l"})
    try:
        e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, misses, fake)
    finally:
        F.record_spend = real
    after = json.loads(F.MISSES.read_text()) if F.MISSES.exists() else {}
    check("N4: the failed generate is saved as a miss though the ledger failed",
          after.get("ledgerfailx", {}).get("detail", "").startswith(F.GENERATE_FAILED), after)
    check("N4: the ledger error still surfaces", isinstance(e, PermissionError), repr(e))
_sec("repair 2d", _r2d)



# =============================================================================
# S7 repair 3 (gate review of 934dd4fad, .lh/S7/review-*): money edges.
# =============================================================================
import ssl


def _miss(d="no captions", **extra):
    return dict({"conference": "x", "reason": "LookupError", "detail": d}, **extra)


print("\n-- generate repair 3: a caption-route retry keeps the generate-failed marker --")
def _r3a():
    _fresh()
    talks = [_GT("gfmarkeraaa", dur=600)]
    misses = {"gfmarkeraaa": _miss(F.GENERATE_FAILED + "job failed (no speech)")}
    real = F.fetch_one
    def still_none(eg, vid, source, key):
        raise LookupError("Subtitles are disabled for this video")
    F.fetch_one = still_none
    try:
        e, out, err = _run_main(["--source", "supadata", "--retry-misses", "--workers", "1",
                                 "--min-year", "2026"], talks, misses, lambda req, timeout=None: None)
    finally:
        F.fetch_one = real
    after = json.loads(F.MISSES.read_text())
    check("R3a: the caption verdict is recorded", "Subtitles are disabled" in after["gfmarkeraaa"]["detail"],
          after)
    reqs = []
    def fake(req, timeout=None):
        reqs.append(req.full_url)
        return Resp(200, {"lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]})
    e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, after, fake)
    check("R3a: the next generate run does not pay for it again", not reqs, reqs)
    a = argparse.Namespace(only=[], priority=None, min_duration=0, year=None, min_year=2026,
                           include_unknown_year=False, retry_misses=True)
    check("R3a: --retry-misses on the generate run still selects it",
          [t["id"] for t in F.select_generate(talks, a, after)] == ["gfmarkeraaa"])
_sec("repair 3a", _r3a)


print("\n-- generate repair 3: an interrupted paid request is in the ledger --")
def _r3b():
    _fresh()
    talks = [_GT("interrupta1", dur=1800)]
    def ctrl_c(req, timeout=None):
        raise KeyboardInterrupt
    e, out, err = _run_main(["--source", "supadata-generate", "--workers", "1", "--min-year", "2026",
                             "--limit", "1"], talks, {"interrupta1": _miss()}, ctrl_c)
    led = F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log"
    got = led.read_text() if led.exists() else "no ledger"
    check("R3b: Ctrl-C during the paid request still writes the ledger line",
          got == f"{date.today():%Y-%m-%d} 60\n", (got, repr(e)))
_sec("repair 3b", _r3b)


print("\n-- generate repair 3: a job id stays cached until its outcome is on disk --")
def _r3c():
    _fresh()
    talks = [_GT("savefailaaa", dur=600)]
    def fake(req, timeout=None):
        if "transcript/job-s" in req.full_url:
            return Resp(200, {"status": "completed", "lang": "en",
                              "content": [{"text": "a", "offset": 0, "duration": 1000}]})
        return Resp(202, {"jobId": "job-s"})
    real = F.save
    def disk_full(*a, **k):
        raise OSError("disk full")
    F.save = disk_full
    try:
        e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, {"savefailaaa": _miss()}, fake)
    finally:
        F.save = real
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    after = json.loads(F.MISSES.read_text())
    check("R3c: a failed save keeps the job id", jobs.get("savefailaaa", {}).get("jobId") == "job-s", jobs)
    check("R3c: a failed save is not a verdict on the video", after.get("savefailaaa") == _miss(), after)
    reqs = []
    def fake2(req, timeout=None):
        reqs.append(req.full_url)
        return fake(req)
    e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, after, fake2)
    check("R3c: the rerun resumes the job, no second submission",
          reqs and not any("mode=generate" in u for u in reqs), reqs)
    check("R3c: the rerun saves the transcript", F.atu.transcript_path("savefailaaa").exists())
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("R3c: once saved, the job id is dropped", "savefailaaa" not in jobs, jobs)
    _fresh()
    def failed_job(req, timeout=None):
        if "transcript/job-ff" in req.full_url:
            return Resp(200, {"status": "failed", "error": "no speech"})
        return Resp(202, {"jobId": "job-ff"})
    e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, {"savefailaaa": _miss()}, failed_job)
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    after = json.loads(F.MISSES.read_text())
    check("R3c: a failed job's id is dropped once its miss is saved",
          "savefailaaa" not in jobs and after["savefailaaa"]["detail"].startswith(F.GENERATE_FAILED), (jobs, after))
_sec("repair 3c", _r3c)


print("\n-- generate repair 3: a request that never left is not charged --")
def _r3d():
    _fresh()
    talks = [_GT("tlsfailaaaa", dur=600), _GT("tlsfailbbbb", dur=900)]
    misses = {t["id"]: _miss() for t in talks}
    def tls(req, timeout=None):
        raise urllib.error.URLError(ssl.SSLCertVerificationError(1, "certificate verify failed"))
    e, out, err = _run_main(_ARGV + ["--limit", "2"], talks, misses, tls)
    led = F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log"
    check("R3d: a TLS failure before sending writes no ledger line", not led.exists(),
          led.read_text() if led.exists() else None)
    check("R3d: and charges nothing", not F._generate_charged, F._generate_charged)
    check("R3d: and records no miss", json.loads(F.MISSES.read_text()) == misses)
    _fresh()
    seen = []
    def unreachable_then_ok(req, timeout=None):
        seen.append(req.full_url)
        if len(seen) == 1:
            raise urllib.error.URLError(OSError(101, "Network is unreachable"))
        return Resp(200, {"lang": "en", "content": [{"text": "a", "offset": 0, "duration": 1000}]})
    urllib.request.urlopen = unreachable_then_ok
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("R3d: an unreachable network is retried", exc is None and len(seen) == 2, (repr(exc), seen))
    _fresh()
    class Html(Resp):
        def __init__(self):
            self.status, self._b = 200, b"<!DOCTYPE html><html>Browser Isolation</html>"
    urllib.request.urlopen = lambda req, timeout=None: Html()
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("R3d: an intercepting proxy's HTML page is not a charge",
          isinstance(exc, F.TransientError) and "VID" not in F._generate_charged, (repr(exc), F._generate_charged))
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": [
        None, {"text": "real words", "offset": 0, "duration": 1000}]}))])
    check("R3e: a null item in the content list is not saved as text",
          exc is None and res and "None" not in " ".join(x["text"] for x in res[0]), (repr(exc), res))
_sec("repair 3d", _r3d)



# =============================================================================
# S7 repair 4 (second gate review): 206 billing, the prune under
# --retry-misses, generate runs one talk at a time, undecodable bodies.
# =============================================================================
print("\n-- generate repair 4: a 206 costs what its header says --")
def _r4a():
    for hdr, want in (("0", None), (None, None), ("1", "1")):
        _fresh()
        talks = [_GT("partialaaaa", dur=1800)]
        def fake(req, timeout=None, hdr=hdr):
            return HResp(206, {"error": "transcript-unavailable", "message": "Transcript Unavailable"},
                         {"x-billable-requests": hdr} if hdr is not None else {})
        e, out, err = _run_main(_ARGV + ["--limit", "1"], talks, {"partialaaaa": _miss()}, fake)
        led = F.CONFIG_DIR / f"credits-{date.today():%Y-%m}.log"
        got = led.read_text() if led.exists() else None
        check(f"R4a: a 206 with header {hdr} → ledger {want}",
              got == (f"{date.today():%Y-%m-%d} {want}\n" if want else None), got)
        after = json.loads(F.MISSES.read_text())
        check(f"R4a: the 206 (header {hdr}) is a generate miss",
              after["partialaaaa"]["detail"].startswith(F.GENERATE_FAILED), after)
_sec("repair 4a", _r4a)


print("\n-- generate repair 4: --retry-misses keeps a new job that did not finish --")
def _r4b():
    _fresh()
    talks = [_GT("retryjobaaa", dur=600)]
    misses = {"retryjobaaa": _miss(F.GENERATE_FAILED + "job failed (old)")}
    def fake(req, timeout=None):
        if "transcript/job-rt" in req.full_url:
            raise http(503)
        return Resp(202, {"jobId": "job-rt"})
    e, out, err = _run_main(_ARGV + ["--limit", "1", "--retry-misses"], talks, misses, fake)
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("R4b: the new job id survives the run's prune", jobs.get("retryjobaaa", {}).get("jobId") == "job-rt",
          (jobs, err[-200:]))
_sec("repair 4b", _r4b)


print("\n-- generate repair 4: a generate run takes one talk at a time --")
def _r4c():
    _fresh()
    talks = [_GT("serialaaaaa", dur=600), _GT("serialbbbbb", dur=700)]
    used = []
    real_par, real_ser = F.run_parallel, F.run_serial
    F.run_parallel = lambda *a, **k: (used.append("parallel"), real_par(*a, **k))[1]
    F.run_serial = lambda *a, **k: (used.append("serial"), real_ser(*a, **k))[1]
    try:
        e, out, err = _run_main(["--source", "supadata-generate", "--workers", "8", "--min-year", "2026",
                                 "--limit", "2"], talks, {t["id"]: _miss() for t in talks},
                                lambda req, timeout=None: Resp(200, {"lang": "en", "content": [
                                    {"text": "a", "offset": 0, "duration": 1000}]}))
    finally:
        F.run_parallel, F.run_serial = real_par, real_ser
    check("R4c: --workers 8 still runs serially", used == ["serial"], (used, repr(e)))
    _fresh()
    talks = [_GT("ctrlcaaaaaa", dur=900), _GT("ctrlcbbbbbb", dur=600)]
    calls = [0]
    def fake(req, timeout=None):
        calls[0] += 1
        if "ctrlcaaaaaa" in req.full_url:
            return Resp(200, {"lang": "en", "content": []})       # no speech: a verdict
        raise KeyboardInterrupt
    e, out, err = _run_main(_ARGV + ["--limit", "2"], talks, {t["id"]: _miss() for t in talks}, fake)
    after = json.loads(F.MISSES.read_text())
    check("R4c: a verdict reached before Ctrl-C is saved",
          after["ctrlcaaaaaa"]["detail"].startswith(F.GENERATE_FAILED), after)
    check("R4c: the interrupted talk keeps its old miss", after["ctrlcbbbbbb"] == _miss(), after)
_sec("repair 4c", _r4c)


print("\n-- generate repair 4: an undecodable body is not a verdict --")
def _r4d():
    _fresh()
    class Bad(Resp):
        def __init__(self):
            self.status, self._b = 200, b'{"lang":"en","content":"\xff\xfe"}'
    urllib.request.urlopen = lambda req, timeout=None: Bad()
    res, exc = _call(lambda: F.fetch_supadata_generate("VID", "K"))
    check("R4d: invalid UTF-8 is transient, not a miss",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
_sec("repair 4d", _r4d)


print("\n-- --video ID: only the named videos are candidates (D4, 2026-12-10) --")
def _video_select():
    # select(): every source honours the filter, in select()'s order.
    a = types.SimpleNamespace(only=[], priority=None, min_duration=0, year=None,
                              min_year=None, include_unknown_year=False,
                              videos=["v2025aaaaaa", "v2024aaaaaa"])
    got = [t["id"] for t in F.select(CORPUS, a, {})]
    check("--video: select() keeps only the named videos", got == ["v2024aaaaaa", "v2025aaaaaa"], got)
    a.videos = []
    got = [t["id"] for t in F.select(CORPUS, a, {})]
    check("--video: no --video selects as before", got == ALL, got)
    # select_generate(): the filter narrows; it never widens past its rules.
    talks = [_GT("vidpickaaaa", dur=1200), _GT("vidpickbbbb", dur=2400),
             _GT("vidskipaaaa", dur=3600), _GT("vidmembersa", dur=600),
             _GT("vidnomissaa", dur=900)]
    m = lambda d: {"conference": "x", "reason": "TranscriptsDisabled", "detail": d}
    misses = {"vidpickaaaa": m("Subtitles are disabled for this video"),
              "vidpickbbbb": m("Subtitles are disabled for this video"),
              "vidskipaaaa": m("Subtitles are disabled for this video"),
              "vidmembersa": m("goto: this talk requires channel membership")}
    g = types.SimpleNamespace(only=[], priority=None, min_duration=0, year=None, min_year=None,
                              include_unknown_year=False, retry_misses=False, source=GEN,
                              videos=["vidpickaaaa", "vidpickbbbb"])
    got = [t["id"] for t in F.select_generate(talks, g, misses)]
    check("--video: select_generate() takes only the named misses, longest first",
          got == ["vidpickbbbb", "vidpickaaaa"], got)
    g.videos = ["vidmembersa", "vidnomissaa"]
    got = [t["id"] for t in F.select_generate(talks, g, misses)]
    check("--video: a named members-only or non-miss video is still never bought", got == [], got)
_sec("--video select", _video_select)


def _video_main():
    talks = [_GT("vidpickaaaa", dur=600), _GT("vidpickbbbb", dur=1200),
             _GT("vidskipaaaa", dur=3600)]
    misses = {t["id"]: _miss("Subtitles are disabled for this video") for t in talks}
    # An id not in the catalogue is an error before any request, not a skip.
    _fresh()
    reqs, fake_open = _recording_urlopen()
    e, out, err = _run_main(_ARGV + ["--limit", "5", "--video", "vidpickaaaa",
                                     "--video", "notcataloga"], talks, misses, fake_open)
    check("--video: an id not in the catalogue exits non-zero, past argparse",
          isinstance(e, SystemExit) and e.code not in (0, None)
          and "unrecognized arguments" not in err, (repr(e), err[-160:]))
    check("--video: the error names the unknown id",
          "notcataloga" in (out + err + str(e)) and "unrecognized arguments" not in err,
          (out + err + str(e))[-200:])
    check("--video: an unknown id means no HTTP request", reqs == [], reqs)
    # The named videos, and only those, are bought.
    _fresh()
    reqs, fake_open = _recording_urlopen()
    e, out, err = _run_main(_ARGV + ["--limit", "5", "--video", "vidpickaaaa",
                                     "--video", "vidpickbbbb"], talks, misses, fake_open)
    check("--video: the run completes", e is None or (isinstance(e, SystemExit) and e.code in (0, None)),
          (repr(e), err[-200:]))
    asked = sorted({v for v in ("vidpickaaaa", "vidpickbbbb", "vidskipaaaa")
                    if any(v in r for r in reqs)})
    check("--video: only the named videos are requested", asked == ["vidpickaaaa", "vidpickbbbb"],
          (asked, reqs))
    check("--video: an unnamed miss gets no transcript",
          not F.atu.transcript_path("vidskipaaaa").exists())
    after = json.loads(F.MISSES.read_text())
    check("--video: an unnamed miss keeps its caption detail",
          after.get("vidskipaaaa") == misses["vidskipaaaa"], after.get("vidskipaaaa"))
    # --limit still caps a --video run.
    _fresh()
    reqs, fake_open = _recording_urlopen()
    e, out, err = _run_main(_ARGV + ["--limit", "1", "--video", "vidpickaaaa",
                                     "--video", "vidpickbbbb"], talks, misses, fake_open)
    asked = sorted({v for v in ("vidpickaaaa", "vidpickbbbb") if any(v in r for r in reqs)})
    check("--video: --limit 1 still buys one video, the longest named", asked == ["vidpickbbbb"],
          (asked, reqs))
    # --help documents it.
    out = io.StringIO()
    saved, sys.argv = sys.argv, ["fetch_transcripts.py", "--help"]
    with contextlib.redirect_stdout(out):
        _r, _e = _call(F.main)
    sys.argv = saved
    check("--video: listed in --help", "--video" in out.getvalue(), out.getvalue()[-300:])
_sec("--video main", _video_main)



print("\n-- S8 discussion: segment order, 407/408, a 202 without a job id --")
def _s8d():
    # F2: generate answers can carry a seam fragment whose offset is earlier
    # than the segment before it (seen on 9 of the 11 tier-1 talks). The saved
    # list is in time order, keeps every segment, and stays exact.
    _fresh()
    content = [{"text": "one", "offset": 0, "duration": 1000},
               {"text": "three", "offset": 5000, "duration": 1000},
               {"text": "two", "offset": 2000, "duration": 1000},
               {"text": "four", "offset": 9000, "duration": 1000}]
    res, exc, seen = _gen_fetch([("mode=generate", Resp(200, {"lang": "en", "content": content}))])
    segs, timing = (res[0], res[2]) if res else ([], None)
    starts = [s["start"] for s in segs]
    check("S8-F2: generated segments are saved in time order", starts == sorted(starts) and len(starts) == 4,
          (starts, repr(exc)))
    check("S8-F2: reordering keeps every segment's text",
          sorted(s["text"] for s in segs) == ["four", "one", "three", "two"], segs)
    check("S8-F2: a reordered answer is still exact", timing == "exact", timing)
    # F4: 407 (a proxy wants credentials) and 408 (the server gave up waiting
    # for the request) say nothing about the video, on submission or polling.
    for code in (407, 408):
        _fresh()
        res, exc, seen = _gen_fetch([("mode=generate", http(code))] * 4)
        check(f"S8-F4: a submission {code} is not a verdict on the video",
              exc is not None and not F.about_the_video(exc)
              and F.GENERATE_FAILED not in str(exc), repr(exc))
        _fresh()
        res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {"jobId": f"job-{code}"}))]
                                    + [(f"transcript/job-{code}", http(code))] * 4)
        check(f"S8-F4: a poll {code} is not a verdict on the video",
              exc is not None and not F.about_the_video(exc), repr(exc))
        jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
        check(f"S8-F4: a poll {code} keeps the cached job id, so a rerun does not buy it again",
              jobs.get("VID", {}).get("jobId") == f"job-{code}", jobs)
    # F5: an accepted request (202) without a job id has no result to wait
    # for; it is not "no speech detected".
    for body in ({}, {"jobId": ""}):
        _fresh()
        res, exc, seen = _gen_fetch([("mode=generate", Resp(202, body))])
        check(f"S8-F5: a 202 with {body} is not a verdict on the video",
              exc is not None and not F.about_the_video(exc)
              and F.GENERATE_FAILED not in str(exc), repr(exc))
        check(f"S8-F5: a 202 with {body} is still counted as charged",
              "VID" in (getattr(F, "_generate_charged", None) or {}), getattr(F, "_generate_charged", None))
_sec("S8 discussion", _s8d)



print("\n-- S8 discussion N1: a 202 without a job id is not bought twice --")
def _s8n1():
    _fresh()
    res, exc, seen = _gen_fetch([("mode=generate", Resp(202, {}))])
    jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
    check("S8-N1: the job cache remembers an accepted request without a job id",
          "VID" in jobs and not jobs["VID"].get("jobId"), jobs)
    res, exc, seen = _gen_fetch([])
    check("S8-N1: a rerun sends no request for it", seen == [], seen)
    check("S8-N1: a rerun is transient, not a verdict on the video",
          isinstance(exc, F.TransientError) and not F.about_the_video(exc), repr(exc))
    check("S8-N1: the refusal names the job cache, the way to pay again",
          exc is not None and str(F.GEN_JOBS) in str(exc), repr(exc))
_sec("S8 discussion N1", _s8n1)



# =============================================================================
# S26: fetcher guards (red first). The rules specs/transcripts.md used to state
# in prose, now enforced by fetch_transcripts.py itself. Every request is faked.
# =============================================================================
_S26_SOURCES = ["auto", "exact", "youtube", "ytdlp", "supadata", "kome"]


def _s26_fetch_recorder(result=None, exc=None):
    calls = []

    def fake(eg, vid, source, key=None):
        calls.append((vid, source))
        if exc is not None:
            raise exc
        return result
    return calls, fake


print("\n-- S26 guard 1: CI or GITHUB_ACTIONS ends every route before any request --")
def _s26_ci():
    routes = ([["--source", s, "--workers", "1"] for s in _S26_SOURCES]
              + [["--probe"], ["--source", "supadata", "--probe"],
                 ["--source", GEN, "--limit", "1", "--workers", "1"],
                 ["--retry-misses", "--workers", "1"], ["--video", "ciaaaaaaaaa"]])
    for var in ("CI", "GITHUB_ACTIONS"):
        for argv in routes:
            _fresh()
            calls, F.fetch_one = _s26_fetch_recorder(exc=LookupError("fake: no captions"))
            reqs, fake_open = _recording_urlopen()
            os.environ.pop("CI", None)
            os.environ.pop("GITHUB_ACTIONS", None)
            os.environ[var] = "true"
            try:
                e, out, err = _run_main(argv, [_GT("ciaaaaaaaaa")], {}, fake_open)
            finally:
                os.environ.pop(var, None)
            msg = str(getattr(e, "code", "") or "")
            name = f"{var} set, {' '.join(argv)}"
            check(f"S26-1: {name}: exits", isinstance(e, SystemExit) and e.code not in (0, None),
                  (repr(e), out[-160:]))
            check(f"S26-1: {name}: the exit message names {var}", var in msg, msg)
            check(f"S26-1: {name}: no fetch and no HTTP request", calls == [] and reqs == [],
                  (calls, reqs))
            check(f"S26-1: {name}: _misses.json untouched",
                  json.loads(F.MISSES.read_text()) == {}, F.MISSES.read_text())
    # An empty value still counts: GitHub sets these to "true", but a runner
    # that exports CI= is still a runner.
    _fresh()
    calls, F.fetch_one = _s26_fetch_recorder(exc=LookupError("fake"))
    os.environ["GITHUB_ACTIONS"] = ""
    try:
        e, out, err = _run_main(["--workers", "1"], [_GT("ciaaaaaaaaa")], {}, _recording_urlopen()[1])
    finally:
        os.environ.pop("GITHUB_ACTIONS", None)
    check("S26-1: GITHUB_ACTIONS= (empty) still exits before any fetch",
          isinstance(e, SystemExit) and calls == [], (repr(e), calls))
_sec("S26 guard 1", _s26_ci)


print("\n-- S26 guard 2: without an importable yt-dlp, re-exec into tools/.venv --")
def _s26_venv():
    real_execv = os.execv
    saved_mod = sys.modules.get("yt_dlp", "absent")
    tmp = _fresh()
    venv_py = tmp / ".venv" / "bin" / "python"
    venv_py.parent.mkdir(parents=True)
    venv_py.write_text("#!/bin/sh\n")
    execs = []

    class Execd(BaseException):
        pass

    def fake_execv(exe, argv):
        execs.append((str(exe), [str(a) for a in argv], os.environ.get("ATU_FETCH_REEXECED")))
        raise Execd()

    def run(argv, importable, venv, marker):
        _fresh()
        F.VENV_PYTHON = venv
        calls, F.fetch_one = _s26_fetch_recorder(exc=LookupError("fake: no captions"))
        execs.clear()
        if importable:
            if saved_mod in ("absent", None):
                sys.modules["yt_dlp"] = types.ModuleType("yt_dlp")
            else:
                sys.modules["yt_dlp"] = saved_mod
        else:
            sys.modules["yt_dlp"] = None      # `import yt_dlp` raises ImportError
        if marker:
            os.environ["ATU_FETCH_REEXECED"] = "1"
        else:
            os.environ.pop("ATU_FETCH_REEXECED", None)
        os.execv = fake_execv
        try:
            e, out, err = _run_main(argv, [_GT("venvaaaaaaa")], {}, _recording_urlopen()[1])
        finally:
            os.execv = real_execv
            os.environ["ATU_FETCH_REEXECED"] = "1"
        return e, calls, err

    try:
        argv = ["--source", "kome", "--limit", "3", "--workers", "1"]
        e, calls, err = run(argv, importable=False, venv=venv_py, marker=False)
        check("S26-2: yt-dlp missing and tools/.venv/bin/python present: execs once",
              len(execs) == 1, execs)
        if execs:
            exe, args, mark = execs[0]
            check("S26-2: execs the venv interpreter", exe == str(venv_py), exe)
            check("S26-2: argv is the venv interpreter, this script, then the same arguments",
                  args[0] == str(venv_py) and args[1].endswith("fetch_transcripts.py")
                  and args[2:] == argv, args)
            check("S26-2: the script path it re-runs exists",
                  pathlib.Path(args[1]).is_file(), args[1])
            check("S26-2: the re-exec'd process inherits the loop marker", mark, mark)
        check("S26-2: no fetch before the re-exec", calls == [], calls)
        e, calls, err = run(argv, importable=False, venv=venv_py, marker=True)
        check("S26-2: already re-exec'd once (marker set): no second exec", execs == [], execs)
        e, calls, err = run(argv, importable=False, venv=tmp / "no-venv" / "python", marker=False)
        check("S26-2: no tools/.venv/bin/python: no exec, the run goes on", execs == [], execs)
        e, calls, err = run(argv, importable=True, venv=venv_py, marker=False)
        check("S26-2: yt-dlp importable: no exec", execs == [], execs)
        os.environ["CI"] = "true"
        try:
            e, calls, err = run(argv, importable=False, venv=venv_py, marker=False)
        finally:
            os.environ.pop("CI", None)
        check("S26-2: under CI the refusal comes first, nothing is exec'd",
              execs == [] and isinstance(e, SystemExit), (execs, repr(e)))
    finally:
        os.execv = real_execv
        if saved_mod == "absent":
            sys.modules.pop("yt_dlp", None)
        else:
            sys.modules["yt_dlp"] = saved_mod
        os.environ["ATU_FETCH_REEXECED"] = "1"
_sec("S26 guard 2", _s26_venv)


print("\n-- S26 guard 3: only a fact about the video can be written to _misses.json --")
def _http_error(code):
    return urllib.error.HTTPError("https://api.example/x", code, "refused", {}, None)


def _s26_miss():
    _fresh()
    Miss = getattr(F, "Miss", None)
    check("S26-3: fetch_transcripts.Miss exists", Miss is not None)
    if Miss is None:
        return
    t = {"id": "missaaaaaaa", "conference": "x", "title": "t"}
    m = Miss.of(t, LookupError("Subtitles are disabled for this video"))
    check("S26-3: a LookupError is a miss with conference, reason and detail",
          isinstance(m, dict) and m == {"conference": "x", "reason": "LookupError",
                                        "detail": "Subtitles are disabled for this video"}, m)
    chained = LookupError("wrapped")
    chained.__cause__ = _http_error(402)
    not_facts = [
        ("BlockedError", F.BlockedError("ip")),
        ("AccountError", F.AccountError("no credits")),
        ("TransientError", F.TransientError("timeout")),
        ("RateLimited", F.RateLimited("429")),
        ("HTTP 402", _http_error(402)),
        ("HTTP 402 as the cause of a LookupError", chained),
    ]
    for name, exc in not_facts:
        r, err = _call(Miss.of, t, exc)
        check(f"S26-3: {name} cannot become a miss: Miss.of raises",
              r is None and isinstance(err, Exception), (r, repr(err)))
        check(f"S26-3: {name} is not about the video", not F.about_the_video(exc), repr(exc))
    # The writer takes only Miss values: a hand-built dict is refused, and the
    # file is not touched.
    F.atu.write_json(F.MISSES, {"keepaaaaaaa": {"conference": "x", "reason": "LookupError",
                                                "detail": "no captions"}})
    before = F.MISSES.read_text()
    r, err = _call(F.save_misses, F.load_misses(),
                   {"missaaaaaaa": {"conference": "x", "reason": "AccountError", "detail": "402"}})
    check("S26-3: save_misses refuses a value that is not a Miss",
          isinstance(err, Exception), repr(err))
    check("S26-3: a refused save leaves _misses.json as it was", F.MISSES.read_text() == before,
          F.MISSES.read_text())
    # End to end, both runners: an HTTP 402 that escapes a route raw is left
    # retryable, not recorded as "no captions".
    for workers in ("1", "4"):
        _fresh()
        calls, F.fetch_one = _s26_fetch_recorder(exc=_http_error(402))
        e, out, err = _run_main(["--source", "kome", "--workers", workers],
                                [_GT("pay4aaaaaaa"), _GT("pay4bbbbbbb")], {}, _recording_urlopen()[1])
        misses = json.loads(F.MISSES.read_text())
        check(f"S26-3: --workers {workers}: a raw HTTP 402 is never written to _misses.json",
              misses == {} and len(calls) >= 1, (misses, calls, repr(e)))
        _fresh()
        calls, F.fetch_one = _s26_fetch_recorder(exc=LookupError("no captions"))
        e, out, err = _run_main(["--source", "kome", "--workers", workers],
                                [_GT("nocapaaaaaa")], {}, _recording_urlopen()[1])
        misses = json.loads(F.MISSES.read_text())
        check(f"S26-3: --workers {workers}: a real no-captions verdict is still recorded",
              misses.get("nocapaaaaaa", {}).get("detail") == "no captions", (misses, repr(e)))
_sec("S26 guard 3", _s26_miss)


print("\n-- S26 guard 4: a run that wrote files names the follow-up --")
FOLLOW_UP = "python3 sync_catalog.py && python3 build_index.py"
def _s26_next():
    seg = [{"start": 0.0, "duration": 1.0, "text": "hello world"}]
    _fresh()
    calls, F.fetch_one = _s26_fetch_recorder(result=(seg, "en", True, "exact", "kome"))
    e, out, err = _run_main(["--source", "kome", "--workers", "1"], [_GT("nextaaaaaaa")], {},
                            _recording_urlopen()[1])
    check("S26-4: a run that wrote a transcript prints the follow-up", FOLLOW_UP in out, out[-300:])
    _fresh()
    calls, F.fetch_one = _s26_fetch_recorder(exc=LookupError("no captions"))
    e, out, err = _run_main(["--source", "kome", "--workers", "1"], [_GT("nextbbbbbbb")], {},
                            _recording_urlopen()[1])
    check("S26-4: a run that wrote nothing does not", FOLLOW_UP not in out, out[-300:])
_sec("S26 guard 4", _s26_next)


print("\n-- M21: the hardening added after the S26 red commit --")
def _m21_hardening():
    talk = {"id": "m21aaaaaaaa", "conference": "x"}

    def refused(exc):
        try:
            F.Miss.of(talk, exc)
        except F.NotAMiss:
            return True
        return False

    # A Supadata segment with a non-numeric timing: retryable, never a miss.
    answer = {"content": [{"text": "hello", "offset": "soon", "duration": 1000}], "lang": "en"}
    saved = F._supadata_get
    F._supadata_get = lambda url, key: (200, answer)
    try:
        F._supadata_once("m21aaaaaaaa", "K", "en")
        exc = None
    except Exception as e:  # noqa: BLE001
        exc = e
    finally:
        F._supadata_get = saved
    check("M21: a non-numeric Supadata offset raises TransientError",
          isinstance(exc, F.TransientError), repr(exc))
    check("M21: ... and Miss.of refuses it", exc is not None and refused(exc), repr(exc))
    # R5: 202 without a job id is transient; 206 without content is a verdict.
    for status, want in ((202, F.TransientError), (206, LookupError)):
        F._supadata_get = lambda url, key, st=status: (st, {})
        try:
            F._supadata_once("m21aaaaaaaa", "K", "en")
            got = None
        except Exception as e:  # noqa: BLE001
            got = e
        finally:
            F._supadata_get = saved
        check(f"M21: Supadata ({status}, {{}}) raises {want.__name__}",
              type(got) is want, repr(got))
        check(f"M21: ... and Miss.of {'refuses' if status == 202 else 'accepts'} it",
              got is not None and refused(got) == (status == 202), repr(got))
    # R4: a timing float() cannot read is malformed on every route, not a miss.
    try:
        float("soon")
    except ValueError as e:
        check("M21: a ValueError from a generate answer's duration is not a miss", refused(e))
    with tempfile.TemporaryDirectory() as d:
        j3 = os.path.join(d, "x.json3")
        with open(j3, "w", encoding="utf-8") as f:
            json.dump({"events": [{"tStartMs": "soon", "segs": [{"utf8": "hi"}]}]}, f)
        try:
            F.parse_json3(j3)
            got = None
        except Exception as e:  # noqa: BLE001
            got = e
        check("M21: parse_json3 with tStartMs 'soon' fails, and Miss.of refuses it",
              got is not None and refused(got), repr(got))
    check("M21: LookupError('no captions') is still a miss", not refused(LookupError("no captions")))
    # Run 3: youtube-transcript-api client-side failures are not misses.
    for name in sorted(F.YTA_CLIENT_SIDE):
        check(f"M21: youtube-transcript-api {name} is not a miss", refused(type(name, (Exception,), {})("x")))
    for name in sorted(F.YTA_VIDEO_VERDICTS):
        check(f"M21: youtube-transcript-api {name} is a miss", not refused(type(name, (Exception,), {})("x")))
    try:
        import youtube_transcript_api._errors as yerr
    except ImportError:
        yerr = None
    if yerr is not None:
        unknown = sorted(n for n, c in vars(yerr).items() if isinstance(c, type)
                         and issubclass(c, BaseException) and c.__module__ == yerr.__name__
                         and n not in F.YTA_CLIENT_SIDE | F.YTA_VIDEO_VERDICTS)
        check("M21: every youtube-transcript-api exception is classified (video or client)",
              not unknown, f"add to YTA_VIDEO_VERDICTS or YTA_CLIENT_SIDE: {unknown}")
    # Run 3: kome {"error": ...} is transient; a present empty transcript is a verdict.
    saved_open = urllib.request.urlopen
    try:
        got = kome_with(Resp(200, {"error": "service unavailable"}))
        check("M21: kome {'error': ...} raises TransientError, refused by Miss.of",
              isinstance(got, F.TransientError) and refused(got), repr(got))
        got = kome_with(Resp(200, {"transcript": ""}))
        check("M21: kome {'transcript': ''} is still a LookupError and a miss",
              type(got) is LookupError and not refused(got), repr(got))
    finally:
        urllib.request.urlopen = saved_open
    # Run 3: a 4xx on the Supadata job URL is about the job, not the video.
    answers = [(202, {"jobId": "j"}), LookupError("supadata: HTTP 404")]

    def job_gone(url, key):
        a = answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return a
    F._supadata_get, saved_sleep, F.time.sleep = job_gone, F.time.sleep, lambda s: None
    try:
        F._supadata_once("m21aaaaaaaa", "K", "en")
        got = None
    except Exception as e:  # noqa: BLE001
        got = e
    finally:
        F._supadata_get, F.time.sleep = saved, saved_sleep
    check("M21: a 404 on the Supadata job URL raises TransientError, refused by Miss.of",
          isinstance(got, F.TransientError) and refused(got), repr(got))
    # Run 4: the default is no. An unclassified exception is not a miss.
    import xml.etree.ElementTree as _ET
    try:
        _ET.fromstring("")
    except _ET.ParseError as e:
        check("M21: an XML ParseError (empty caption body) is not a miss", refused(e), repr(e))
    check("M21: an unclassified RuntimeError is not a miss", refused(RuntimeError("?")))
    check("M21: a LookupError subclass nobody named (KeyError) is not a miss", refused(KeyError("k")))
    # Run 4: Supadata with no `content` key (not a 206) is transient.
    for label, script in (
            ("(200, {'error': 'x'})", [(200, {"error": "x"})]),
            ("a 202 job completed without content", [(202, {"jobId": "j"}), (200, {"status": "completed"})])):
        answers = list(script)
        F._supadata_get = lambda url, key: answers.pop(0)
        F.time.sleep = lambda s: None
        try:
            F._supadata_once("m21aaaaaaaa", "K", "en")
            got = None
        except Exception as e:  # noqa: BLE001
            got = e
        finally:
            F._supadata_get, F.time.sleep = saved, saved_sleep
        check(f"M21: Supadata {label} raises TransientError, refused by Miss.of",
              isinstance(got, F.TransientError) and refused(got), repr(got))
    F._supadata_get = lambda url, key: (200, {"content": []})
    try:
        F._supadata_once("m21aaaaaaaa", "K", "en")
        got = None
    except Exception as e:  # noqa: BLE001
        got = e
    finally:
        F._supadata_get = saved
    check("M21: Supadata (200, {'content': []}) stays a LookupError miss",
          type(got) is LookupError and not refused(got), repr(got))
    # Run 4, end to end: a --source youtube run whose fetch raises a ParseError
    # leaves _misses.json empty.
    try:
        _ET.fromstring("")
    except _ET.ParseError as e:
        parse_err = e
    _fresh()
    _calls, F.fetch_one = _s26_fetch_recorder(exc=parse_err)
    _run_main(["--source", "youtube", "--workers", "1"], [_GT("m21bbbbbbbb")], {},
              _recording_urlopen()[1])
    left = json.loads(F.MISSES.read_text()) if F.MISSES.exists() else {}
    check("M21: --source youtube with a ParseError leaves _misses.json without the talk",
          "m21bbbbbbbb" not in left and _calls, (left, _calls))
    wrapped = LookupError("supadata: bad answer")
    wrapped.__cause__ = exc
    check("M21: that TransientError under a LookupError is still refused", refused(wrapped))
    check("M21: an http.client.IncompleteRead is not a miss",
          refused(_httpc.IncompleteRead(b"par")))
    try:
        None.get("content")
    except AttributeError as e:
        check("M21: an AttributeError from a `null` answer is not a miss", refused(e), repr(e))
    m = F.Miss.of(talk, LookupError("no captions"))
    dict.update(m, reason="relabelled")
    try:
        F.save_misses({}, {"m21aaaaaaaa": m})
        ok = False
    except F.NotAMiss:
        ok = True
    check("M21: save_misses refuses a Miss changed with dict.update", ok)
    try:
        F.Miss(conference="x", reason="LookupError", detail="")
        ok = False
    except F.NotAMiss:
        ok = True
    check("M21: Miss(...) called directly raises NotAMiss", ok)
    saved_rel = F.os.path.relpath
    F.os.path.relpath = lambda p, *a: "my dir/tools"
    try:
        line = F.follow_up()
    finally:
        F.os.path.relpath = saved_rel
    check("M21: follow_up quotes a path with a space",
          line.startswith("Next:  cd 'my dir/tools' && "), line)
_sec("M21 hardening", _m21_hardening)


print("\n-- atu-pdh: a retryable failure is never filed as a miss --")
def _pdh():
    talk = {"id": "pdhaaaaaaaa", "conference": "x"}

    def expect(name, exc, miss):
        try:
            F.Miss.of(talk, exc)
            filed = True
        except F.NotAMiss:
            filed = False
        want = LookupError if miss else F.TransientError
        check(f"pdh: {name}: {'a miss' if miss else 'retryable'}",
              type(exc) is want and filed == miss, repr(exc))

    def native(*script):
        F._supadata_off.clear()
        serve(list(script))
        return _call(F.fetch_supadata, "VID", "K")[1]

    for content in ({}, "", None):
        expect(f"native 200 with content {content!r}",
               native(("mode=native", Resp(200, {"content": content}))), False)
    expect("native 200 with content []", native(("mode=native", Resp(200, {"content": []}))), True)
    expect("native 206 with content None", native(("mode=native", Resp(206, {"content": None}))), True)

    internal = {"error": "internal-error", "message": "Internal error", "details": "Try again"}
    for error, miss in ((internal, False), ("something new", False), (None, False),
                        ("no captions", True),
                        ({"error": "transcript-unavailable", "message": "Transcript Unavailable"}, True)):
        expect(f"native job failed, {error!r}",
               native(("mode=native", Resp(202, {"jobId": "j"})),
                      ("transcript/j", Resp(200, {"status": "failed", "error": error}))), miss)

    # Generate is paid by the minute: only a clear service error is retryable.
    for error, miss in ((internal, False), ("something new", True), ("no speech detected", True)):
        _fresh()
        _res, e, _seen = _gen_fetch([
            ("mode=generate", Resp(202, {"jobId": "j-p"})),
            ("transcript/j-p", Resp(200, {"status": "failed", "error": error}))])
        expect(f"generate job failed, {error!r}", e, miss)
        jobs = json.loads(F.GEN_JOBS.read_text()) if F.GEN_JOBS.exists() else {}
        check(f"pdh: generate job failed, {error!r}: the job id is {'kept until saved' if miss else 'dropped'}",
              ("VID" in jobs) == miss, jobs)
        check(f"pdh: generate job failed, {error!r}: still counted as charged",
              "VID" in F._generate_charged, F._generate_charged)
    for body, miss in (({"error": "internal"}, False), (internal, False),
                       ({"lang": "en"}, True), ({"error": "something new"}, True)):
        _fresh()
        _res, e, _seen = _gen_fetch([("mode=generate", Resp(200, body))])
        expect(f"generate 200 without content, {body!r}", e, miss)

    yt = "ERROR: [youtube] VID: "
    for line, miss in (
            (yt + "Some new extractor problem", False),
            (yt + "Requested format is not available. Use --list-formats", False),
            (yt + "Video unavailable. This content isn't available, try again later.", False),
            (yt + "Video unavailable. The uploader has not made this video available in your country", False),
            (yt + "Private video. Sign in if you've been granted access to this video", True),
            (yt + "Video unavailable. This video has been removed by the uploader", True),
            (yt + "Sign in to confirm your age. This video may be inappropriate for some users.", True),
            (yt + "Join this channel to get access to members-only content like this video", True),
            ("ERROR: this video requires channel membership", True)):
        expect(f"yt-dlp {line!r}", ytdlp_with(line), miss)
    expect("yt-dlp 'no subtitles' at exit 0",
           ytdlp_with("[info] There are no subtitles for the requested languages", returncode=0), True)

    saved_open = urllib.request.urlopen
    try:
        expect("kome hasMore",
               kome_with(Resp(200, {"transcript": "hello", "length": "1m 0s", "hasMore": True})), False)
        expect("kome hasMore with an empty transcript",
               kome_with(Resp(200, {"transcript": "", "hasMore": True})), False)
    finally:
        urllib.request.urlopen = saved_open
_sec("atu-pdh", _pdh)


for _k, _v in _saved_env.items():
    if _v is None:
        os.environ.pop(_k, None)
    else:
        os.environ[_k] = _v

for _k, _v in _CI_ENV.items():
    if _v is not None:
        os.environ[_k] = _v

print("\n" + (f"{len(FAILS)} FAILED: {FAILS}" if FAILS else
              "all checks passed"))
sys.exit(1 if FAILS else 0)
