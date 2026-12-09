# Transcripts — fetching YouTube captions

## What

`tools/fetch_transcripts.py` turns a talk record (`data/talks.json`, see
`data-model.md`) into a timed transcript file `data/transcripts/<video_id>.json`.
It is the only stage that talks to YouTube's caption endpoint, and the only
stage that spends money (Supadata credits). It runs on a real machine, by
hand or daily from `tools/refresh_local.sh` (capped at `--limit 300` credits
a run) — never from CI, because YouTube blocks GitHub's IP ranges outright.

Responsible for:

- Choosing which talks to fetch (`select()`), re-derived from disk on every run.
- Walking a **route ladder** per talk — two free routes from this machine's IP,
  one paid and one free route from somebody else's — cheapest first, exact
  timings before estimates.
- Classifying every failure into one of **four classes**, exactly one of which
  (`LookupError`) is a fact about the video and is recorded in
  `data/transcripts/_misses.json`. The other three leave the talk retryable.
- Rationing the **per-IP quota** with an egress pool (direct IP plus optional
  proxies), benching a blocked identity and carrying on down the rest.
- One **opt-in paid route outside the ladder**, `--source supadata-generate`:
  AI transcription from the audio for known misses, by name only, capped by
  `--limit`, with its spend written to the credit ledger (see
  [The generate route](#the-generate-route---source-supadata-generate)).

Not responsible for:

- InfoQ transcripts (`source: "infoq"`, 228 files): produced by `tools/infoq.py`
  — see `catalog-sync.md`. The 356 files carrying `imported_from` came in via
  `import_kb.py`, same spec.
- Transcripts from other official conference sites. Checked 2026-12-09
  (plan S6) for every conference with a 2026 miss: apart from InfoQ, none
  publishes one that an anonymous client may fetch (slides, AI summaries or
  a signed-in app at most; RSAC's and Databricks' terms forbid automated
  access, though Databricks' session pages show a timestamped Kaltura
  transcript to anyone). So `infoq.py` stays the only site route; the per-conference
  findings are in `ai-conferences.md`.
- Folding transcripts into markdown or the indexes: `sync_catalog.py` then
  `build_index.py` (`catalog-sync.md`, `search-cli.md`, `search-browser.md`).
  A transcript on disk is invisible to every reader until both have run.
- Descriptions/metadata: `enrich.py` (`catalog-sync.md`). Note that its yt-dlp
  route draws on the **same** per-IP allowance as the free transcript routes.

Corpus as of 2026-09-03: 3,174 transcript files (`supa` 2,491 · `yt` 455 ·
`infoq` 228; `ytdlp` and `kome` have produced none that survive), 29 misses,
all `LookupError`. 2,946 are `timing: "exact"`, 228 `"estimated"` (all InfoQ).
Languages: 3,143 `en`, 12 `hi` (see How), a handful of `de/es/ja/no/lt/...`.

## Where

| Path | What |
|---|---|
| `tools/fetch_transcripts.py` | The fetcher. 1,727 lines; module docstring is an accurate short manual. |
| `tools/test_fetch_transcripts.py` | Offline suite (fake HTTP, fake allowances, ~1 s). `cd tools && python3 test_fetch_transcripts.py`. |
| `tools/atu.py` | Shared helpers the fetcher leans on (below). |
| `tools/requirements.txt` | `youtube-transcript-api>=1.0`, `yt-dlp>=2025.1.1` — the only third-party deps in the repo; installed in `tools/.venv` (gitignored). |
| `data/transcripts/<id>.json` | One file per YouTube id, compact JSON. |
| `data/transcripts/_misses.json` | `{video_id: {conference, reason, detail[, generate_failed]}}` — "this video has no captions". Permanent until `--retry-misses`. `generate_failed` keeps an earlier "supadata generate failed: …" detail after a caption route's later verdict replaced it. |
| `logs/` | Gitignored scratch (`.gitignore`: "run logs from local collection runs"). Nothing reads it. |
| `docs/STATE.md` §"Handoff — running a transcript extraction", §"The quota" | Operational prose this spec distils. |
| [Diagrams](#diagrams) | Route ladder, failure classification and egress pool. |
| `docs/GUIDE.md` §"Transcripts, and YouTube's quota", §"Beating the per-IP quota" | Measured yields and the reasoning. |
| `docs/HISTORY.md` §"Bug 7 cannot be fixed by refetching", §"The 402 that was recorded as 'no captions'" | Why the invariants below exist. |

### `tools/fetch_transcripts.py` — map

Constants (`:94-115`): `KOME_API`, `SUPADATA_API`, `OFF_IP_WORKERS = 8`,
`UA` (an honest client string; a Chrome UA makes Zscaler return an HTML
interstitial at HTTP 200), `MISSES`, `LANGUAGES` (preference order, `en` first,
then `de es fr pt it nl ja pl uk`), `YTDLP_SUB_LANGS`.

| Symbol | Line | Purpose |
|---|---|---|
| `base_lang`, `named_lang`, `lang_ok`, `LANG_RANK`, `UNNAMED_LANGS` | 118-158 | Language tag folding (`en-US`/`en-orig` → `en`); `"none"/""` → `"und"`. `lang_ok` decides which track to *ask for*, never whether to keep a talk. |
| `BlockedError`, `AccountError`, `TransientError`, `RateLimited(TransientError)` | 161-194 | The three non-video failure classes. |
| `is_block(e)` | 197 | `BlockedError` or a youtube-transcript-api exception named `IpBlocked`/`TooManyRequests`/`RequestBlocked`. |
| `about_the_video(e)` | 205 | The gate before writing a miss: not a block, not Account, not Transient. Anything else (incl. `LookupError` and any unknown exception) is a miss. |
| `redact`, `normalise_proxy` | 218-238 | Strip creds from printed URLs; accept `host:port:user:pass` vendor lines. |
| `class Egress` | 241 | One identity: `url` (None = direct), `label`, `strikes`, `fetched`, `blocked_until`, lazy `.api`. |
| `class Pool` | 270 | `acquire()` leases the least-used free identity exclusively (returns None when all benched), `release`, `bench(e)` (cooldown, strikes reset), `all_benched`, `recovers_in`. |
| `fetch_kome` | 329 | Route 4. POST, 4 attempts; `<500 && !=429` → `LookupError`; exhausted → `TransientError`; `hasMore` (truncated) → `LookupError`. Returns text segmented by `atu.segment_plain_text`. **Language is `"en"` by assumption**: the response carries only `transcript`, `length`, `hasMore` — no track name — and the request asks for none. The module docstring (route 4) and a comment at the return say so; no per-record marker, so the file schema is unchanged. |
| `supadata_key` | 387 | Reads `SUPADATA_API_KEY` from the environment. |
| `_supadata_get` | 411 | GET with retries. 429 → backoff (honours `Retry-After`, capped `MAX_RETRY_AFTER=60`), then `RateLimited`; 401/402 → `AccountError` and sets module global `_supadata_off` (route retired for the process); other 4xx → `LookupError` (its body read by `_error_body`, "" if cut off); HTML at 200 → `TransientError`; 5xx/URLError/timeout/truncated body (`http.client.HTTPException`) ×4 → `TransientError`. Optional `pace` is called before every attempt (the generate route's polls). |
| `_supadata_once` | 485 | One credit. `mode=native`, `lang=<want>`. 202 → poll `/{jobId}` every 6 s, 15-min deadline → `TransientError`; `status: failed` → `LookupError`. String `content` or 206 → `LookupError` ("no timed transcript"). ms → s. Returns `(segments, lang, availableLangs)`. |
| `fetch_supadata` | 536 | Asks for `en`; if the answer is off `LANGUAGES` **and** `availableLangs` offers an on-list one, re-requests once (second credit). Off-list-only → returned as is, never raised. |
| `GENERATE`, `GEN_ROUTE`, `GENERATE_FAILED`, `MEMBERS_ONLY`, `GEN_CREDITS_PER_MIN = 2`, `GEN_JOB_DEADLINE = 3600`, `GEN_MIN_INTERVAL = 1.0`, `CONFIG_DIR`, `GEN_JOBS`, `_generate_charged`, `_gen_durations`, the locks, `_gen_paced` | 581-622 | The opt-in generate route's constants: the `--source` value, the file's `source` (`supa-gen`), the miss-detail prefix, the members-only marker (as in `refresh_report.py`), the price, the job deadline, the pacing, the ledger directory (`$ATU_ENV_FILE`'s, else `~/.config/ai-talks-universe`), the job cache, the credits reported per video this run, the runtimes of the selection. |
| `generate_credits`, `ledger_path`, `record_spend` | 625-650 | `ceil(duration_s/60) × 2` (≥ 1 minute); `credits-YYYY-MM.log`; append `YYYY-MM-DD N`, nothing when N ≤ 0. |
| `_gen_pace`, `_gen_jobs_load`, `_gen_job_get`, `_gen_job_set`, `_gen_job_try`, `_gen_jobs_prune`, `_billed`, `_gen_submit`, `_gen_poll`, `fetch_supadata_generate` | 653-909 | `mode=generate`, no `lang`. `_gen_submit`: the paid request, retried only on 5xx, 429 or a `URLError` (never left); never resent after a timeout, dropped connection, truncated body or interrupt while waiting (counted as charged, `TransientError`); records `x-billable-requests` per video in `_generate_charged` before reading the body; an HTML page is not a charge. A 202 job id goes to `GEN_JOBS` before `_gen_poll` (every 6 s, up to `GEN_JOB_DEADLINE`; a poll 4xx = job gone → `TransientError`, id dropped) and stays until `_gen_jobs_prune` sees the outcome on disk; a cached job is resumed instead of resubmitted. `failed`, a submission 4xx, 206, empty → `LookupError("supadata generate failed: …")`. A list (null items dropped) with an offset ≥ 0 on every segment → ms → s, `"exact"`; otherwise the words in 25-word pieces through `atu.segment_plain_text` over the runtime (`_gen_durations`), `"estimated"`. `_gen_pace`: ≥ `GEN_MIN_INTERVAL` between requests. Returns `(segments, lang, timing)`. |
| `ytdlp_binary` | 914 | `yt-dlp` beside the running interpreter (venv) else `PATH`. |
| `parse_json3` | 919 | YouTube json3 → segments; drops `aAppend` rollup events (otherwise text is duplicated). |
| `YTDLP_NETWORK_RE`, `fetch_ytdlp` | 943-996 | Route 2. `--sub-langs YTDLP_SUB_LANGS --sub-format json3`, 300 s timeout → `TransientError`. No file: stderr with `429`/`Too Many Requests`/`not a bot` → `BlockedError`; network-looking → `TransientError`; else `LookupError`. Best file by `LANGUAGES` rank. |
| `build_api`, `pick_and_fetch` | 1001-1057 | Route 1. Manual track on `LANGUAGES` > generated on `LANGUAGES` > any translatable track translated to `en` (falls back untranslated on failure) > first track. Reports the language of the text actually fetched. No tracks → `LookupError`. |
| `_route_yta/_route_ytdlp/_route_supadata/_route_kome/_route_supadata_generate` | 1060-1090 | Uniform `(segments, lang, generated, timing)`; kome is the only ladder route that is `"estimated"` (generate only for an untimed answer). |
| `uses_our_ip(source)` | 1093 | True for `auto/exact/youtube/ytdlp` (so false for `supadata-generate`). |
| `off_ip_sources(source, key)` | 1103 | Is any route left that does not spend our IP (kome under auto/kome; supadata, or generate under `supadata-generate`, if key and not retired). |
| `fetch_one(eg, vid, source, key)`, `_run_plan(plan, eg)` | 1110, 1145 | **The ladder.** See below. Under `supadata-generate` the plan is the generate route alone (`AccountError` without a key or once retired); no other source ever plans it. |
| `load_misses`, `save_misses`, `save` | 1182-1250 | `save_misses(misses, fresh)` folds the run's misses into the file's map, drops any id whose transcript is now on disk, keeps an earlier generate failure as `generate_failed` when a caption verdict replaces it, and writes the **whole** map — never a subset. `save` writes the transcript, filed under its real language; prints a note when off-list. |
| `select(talks, args, misses)` | 1253 | What a run works on. See below. |
| `select_generate(talks, args, misses)` | 1276 | What a generate run may spend on: known misses only, minus members-only, earlier generate failures (detail or `generate_failed`; unless `--retry-misses`) and unknown runtimes, same filters and sort as `select()`. |
| `BLOCK_ADVICE`, `ACCOUNT_ADVICE`, `stop_advice` | 1314-1334 | Printed once when a round has nothing left to fetch with. |
| `attempt(pool, t, args, key)` | 1337 | One talk: lease → pace (`--min-delay`..`--max-delay`) → `fetch_one` → on block, bench and retry on the next identity (budget `min(len(pool)+1, 8)`; 1 and no lease for off-IP-only sources) → `save` (an `OSError` there is a `TransientError`: a local disk says nothing about the video). `eg.fetched` counts only `yt`/`ytdlp` successes. |
| `probe` | 1388 | One talk per identity through the *exact* routes only (never kome, so a spent IP cannot read as usable), plus one Supadata call if a key is present (1 credit). Exit 1 if nothing works. |
| `build_pool` | 1429 | `--proxy` + `--proxy-file` lines, deduped. Direct IP is included only when there are no proxies or `--with-direct`. |
| `main` | 1450 | CLI, round loop, `--retry-after` parking. Refuses `supadata-generate` without key or `--limit`, with `--probe` or under `CI`, before any request. |
| `run_generate` | 1584 | One capped generate round; prints the selection and the estimated credits, sets `_gen_durations`, and in a `finally` writes the ledger line first, then `_misses.json`, then prunes the job cache. |
| `spent(pool, args, key)` | 1625 | "Nothing left to fetch with": all identities benched and no off-IP route; for off-IP-only sources, just "no off-IP route". |
| `run_parallel`, `run_serial` | 1637-1727 | Thread pool / serial round. Write misses only via `about_the_video`. |

### `tools/atu.py` — what the fetcher borrows

`TRANSCRIPTS` (`:20`), `WATCH` (`:29`), `is_youtube_id` (`:120`, filters out
InfoQ ids), `segment_plain_text` (`:138`, untimed prose → 25-word estimated
segments; shared with `infoq.py`), `add_year_args`/`year_wanted` (`:723-748`),
`load_talks` (`:751`), `transcript_path` (`:770`), `write_json` (`:782`).

### The route ladder (`fetch_one` `:1110`, `_run_plan` `:1145-1177`)

| # | Name in log | Supplier | Egress | Timing | Cost | Allowed under `--source` |
|---|---|---|---|---|---|---|
| 1 | `yt` | `youtube-transcript-api` | ours (leased `Egress`) | exact | free | `auto exact youtube` |
| 2 | `ytdlp` | `yt-dlp` subprocess, different Innertube client | ours (same lease, `--proxy` passed through) | exact | free | `auto exact ytdlp` |
| 3 | `supa` | supadata.ai `mode=native` | theirs | exact | 1 credit (2 on a language re-request) | `auto exact supadata`, needs key, not retired |
| 4 | `kome` | kome.ai (names no caption track; `language` assumed `en`) | theirs | **estimated** | free | `auto kome` only — never `exact` |
| — | `supa-gen` | supadata.ai `mode=generate` (AI transcription of the audio) | theirs | exact (ms offsets); estimated if the text comes back untimed | **2 credits a minute** | `supadata-generate` only, alone; **not a rung of the ladder** |

Rules the code enforces:

- Routes run in order; a non-block failure moves to the next. Route 1 is
  dropped for an identity after 3 consecutive failures under `auto`
  (`eg.strikes`); a success resets the count.
- A block on route 1 **skips route 2** (same IP, same allowance) but still
  tries 3 and 4. If nothing off-IP is configured the block is re-raised so
  `attempt()` can bench the identity.
- If an off-IP route gives a verdict after our IP was blocked, the verdict
  wins (e.g. Supadata "no captions" is a miss) but the block rides along as
  `e.egress_blocked` so the identity is still benched.
- A block never turns into a kome estimate under `--source exact`. An
  unfetched talk is recoverable; a mislabelled one is not.
- With a single-route plan (`--source supadata`, `--source kome`, ...) the
  exception propagates unchanged.
- Under `auto`, a Supadata `AccountError` falls through to kome (estimated).
  Under `exact` it propagates and ends the round. The module docstring's
  route 3 entry states this; check #11 in the route-planning tests pins it.

### The generate route (`--source supadata-generate`)

For talks whose uploader turned captions off, so no caption route can ever
answer (2026-12-09: 52 of the 2026 misses, "Subtitles are disabled for this
video"). Added in plan S7; nothing has been bought through it yet.

What Supadata's docs say (read 2026-12-09:
<https://docs.supadata.ai/get-transcript>,
<https://docs.supadata.ai/api-reference/endpoint/transcript/transcript.md>,
<https://docs.supadata.ai/api-reference/endpoint/transcript/transcript-get.md>,
<https://docs.supadata.ai/errors>, <https://supadata.ai/pricing>):

- **Request:** the same endpoint and `x-api-key` as route 3, `GET
  /v1/transcript?url=<watch url>&mode=generate`. `lang` is ignored under
  generate; the text comes back in the video's language and the response's
  `lang` names it.
- **Async:** HTTP 202 `{jobId}` for videos over 20 minutes (a generate may also
  switch to a job mid-request); poll `GET /v1/transcript/{jobId}` →
  `status` `queued`/`active`/`completed`/`failed`, with `content`, `lang` at
  the top level and an `error` object on `failed`. Results are kept for an
  hour; polling is free.
- **Segments:** with `text=false` (the default) `content` is a list of
  `{text, offset, duration, lang}`, offsets and durations in ms, the same
  schema as native. The docs do not say generate differs; the fetcher labels
  `timing: "exact"` only when a list with offsets comes back, and a string
  `content` is spread by word position as `"estimated"`. An empty list at 200
  means no speech was detected (and is billed).
- **Errors:** `{error, message, details, documentationUrl}`; 400, 401, 402
  (`upgrade-required`/`payment-failed`), 403 (restricted, members-only), 404,
  429 (`limit-exceeded`), 206 (`transcript-unavailable`), 500, 502.
- **Price:** **2 credits per generated minute** (native: 1 a video). 5xx is
  not charged; an `x-billable-requests` header reports credits (a precharge
  estimate on a 202). Rounding of partial minutes and refunds of failed jobs
  are not documented.

Rules the code enforces (`fetch_supadata_generate`, `select_generate`,
`run_generate`):

- **By name only.** `fetch_one` under any other `--source` never plans it;
  under `supadata-generate` it is the only route. `uses_our_ip` is false, so
  no lease and no pacing.
- **Refused before any request** without `SUPADATA_API_KEY`, without
  `--limit N` (N ≥ 1), with `--probe`, or when `CI` is set. It is not in
  `refresh_local.sh` and not in any workflow.
- **Known misses only** (`select_generate`): a talk is sent only if
  `_misses.json` has it, no transcript is on disk and `talks.json` knows its
  runtime (an unknown runtime is an unknown price); members-only misses
  (`requires channel membership`, the string `refresh_report.py` counts) are
  never sent, and neither is a miss whose detail says `supadata generate
  failed: ` or that carries `generate_failed`, unless `--retry-misses` (which
  pays again). `save_misses` keeps that marker: when a caption route's
  verdict replaces a generate failure, the old detail moves to the entry's
  `generate_failed` field. One round, `--limit` talks, same filters and sort
  as `select()`.
- **Labels:** `source: "supa-gen"`, `auto_generated: true`, `timing: "exact"`
  only when every segment of the list carries a numeric offset ≥ 0 (a JSON
  `false` is not one; a `null` item is dropped); a list with any segment
  missing one, or string content, is cut into 25-word pieces and spread over
  the talk's runtime as `"estimated"`. `language` as the response names it
  (`und` if it names none).
- **Never paid twice** (`_gen_submit`, `_gen_poll`, `GEN_JOBS`): the paid
  request is retried only when it cannot have reached Supadata or was not
  charged: a 5xx, a 429, or any `URLError` (urllib raises one only while
  connecting, in the TLS handshake or while sending: DNS, refused, network
  unreachable, a certificate failure, a connect timeout). After a timeout, a
  dropped connection or a truncated body while waiting for the answer it is
  **not resent** (it may have started a job), counted as charged and left
  `TransientError`; so is anything else that interrupts it in flight (Ctrl-C
  included). The billing header is recorded before the body is read; an HTML
  page at 200 (an intercepting proxy) is not a charge. A 202's job id is
  written to `~/.cache/ai-talks-universe/supadata-generate-jobs.json`
  (replaced whole via a temp file and `os.replace`, under a lock) before
  polling, and stays there **until the outcome is on disk**: `run_generate`
  drops it (`_gen_jobs_prune`) only once the transcript file exists or the
  miss says `supadata generate failed: `. A rerun polls a cached job instead
  of submitting again, so an interrupt, a failed `save()` (an `OSError` there
  is a `TransientError` on every route, never a miss) or a job that finishes
  after Ctrl-C is fetched again rather than bought again, for as long as
  Supadata keeps the result (an hour). A cache that cannot be written is
  reported and ignored: the paid job is still polled. A 4xx on the poll
  (other than 401/402/429) is about the job, not the video: the id is
  dropped, the talk stays retryable. Every generate request (submission,
  poll, and each retry of either) starts at least `GEN_MIN_INTERVAL` = 1 s
  after the previous one, across workers (`_gen_pace`, passed to
  `_supadata_get` as `pace`). Not covered: two generate runs started at the
  same time can both submit one talk, and a worker already past `fetch_one`
  can still submit after another worker's 401/402 retired the route.
- **Failure classes:** a job `failed`, 206, a 4xx on the submission other
  than 401/402/429, a missing or empty transcript →
  `LookupError("supadata generate failed: …")`, a miss with that detail
  (replacing the old one). 401/402 → `AccountError`, retires the route (and
  ends the run); 429 past the backoff → `RateLimited`; 5xx ×4, timeouts, HTML
  at 200, a truncated body (`http.client.IncompleteRead`, on the native route
  too), a job still running after `GEN_JOB_DEADLINE` (60 min) →
  `TransientError`. None of those three is ever a miss.
- **Ledger:** every request Supadata accepted (200 or a 202 job), or that may
  have been accepted (its answer never arrived), is charged in
  `~/.config/ai-talks-universe/credits-YYYY-MM.log` (the directory of
  `$ATU_ENV_FILE` if set, as in `refresh_local.sh`) as one `YYYY-MM-DD N` line
  per run, N = Σ max(`ceil(duration_s / 60) × 2`, the `x-billable-requests`
  header) over those talks (`duration_s` from `talks.json`). Written first in
  a `finally`, then `_misses.json` in a nested `finally`, so an interrupt, a
  402 mid-run or a failed miss-file write still records what was charged, and
  a failed ledger write still saves the verdicts; a run that was charged
  nothing (every request refused, or none ever left) writes no line. A
  resumed job adds nothing. A 202's precharge is not reconciled later (polls
  report 0), and a job that fails on their side is still counted, so the
  line can over-count; it never under-counts. The daily refresh reads the
  same file, so this spend lowers what it may spend that month.

```bash
source ~/.bash_profile && cd tools
.venv/bin/python fetch_transcripts.py --source supadata-generate --min-year 2026 --limit 5
python3 sync_catalog.py && python3 build_index.py
```

### Four kinds of failure (`about_the_video`, `:205`)

| Class | Means | Benches an identity? | Ends the round? | Written to `_misses.json`? |
|---|---|---|---|---|
| `BlockedError` / `IpBlocked` / `TooManyRequests` / `RequestBlocked` — YouTube 429 or "Sign in to confirm you're not a bot", incl. yt-dlp stderr | Verdict on **our IP** | yes, `--proxy-cooldown` min (default 45) | only when `spent()` | **never** |
| `AccountError` — Supadata 401 (bad key) / 402 (no credits) | Verdict on **our account** | no | retires the route; ends round if nothing else off-IP | **never** |
| `TransientError` (incl. `RateLimited`) — 5xx ×4, timeouts, DNS/proxy death, HTML-at-200, stalled job (15 min), Supadata 429 that outlasts backoff | No verdict | no | no; printed as `LEFT`, picked up by a rerun | **never** |
| `LookupError` and anything else — no tracks, empty track, 206, 404, members-only 403, `job failed`, kome `hasMore`, yt-dlp "no subtitles for the requested languages", every "supadata generate failed: …" | Verdict on **the video** | no | no | **yes** (`MISS` in log) |

Log line vocabulary: `ok`, `MISS`, `LEFT` (transient/account in parallel),
`BLOCKED`/`REFUSED`/`LEFT` (serial), plus the once-per-round `BLOCK_ADVICE` or
`ACCOUNT_ADVICE` block.

### The egress pool

- What YouTube meters is an allowance **per egress IP** that refills over
  hours (~20-52 talks a sitting on residential, 22 on mobile; slowing down
  does not raise it). The pool exists so no two workers spend one IP at once.
- Identities: the direct connection (None) and each `--proxy` / `--proxy-file`
  line (`host:port:user:pass` accepted). With proxies configured the direct IP
  is left out unless `--with-direct`. There is no VPN/rotation logic; a proxy
  URL is passed to `GenericProxyConfig` (route 1) and `yt-dlp --proxy` (route 2).
- A block benches only that identity; `attempt()` retries the talk on another
  one immediately rather than deferring it to the next round.
- Default `--workers`: `max(2, min(len(pool), 8))` when the source can use our
  IP; `OFF_IP_WORKERS = 8` when it cannot. Raising `--workers` past the pool
  size only queues — except for `--source supadata`/`kome`, where no lease is
  taken, no pacing sleep applies, and `--workers 32` is real parallelism
  (measured ~250 talks/min vs ~3/min under `exact`).
- No proxy pool has ever been bought for this corpus; Supadata is the lever
  in use (`docs/STATE.md` §"The quota").

### What a run selects (`select`, `:1253-1273`)

All talks with a YouTube id (InfoQ-only skipped), narrowed by `-c/--conference`
(repeatable), `--priority N` (registry priority ≤ N), `--min-duration MIN`,
`--year YYYY` (repeatable) or `--min-year YYYY` (mutually exclusive; unknown
year excluded unless `--include-unknown-year`); minus any talk whose file
exists or whose id is in `_misses.json`. Sorted by `(priority, -duration_s)`:
priority-1 conferences first, longest talks first. `--limit N` truncates
after sorting and caps the run at one round. Nothing is stored between runs.

### CLI flags (`main`, `:1450-1581`)

| Flag | Default | Note |
|---|---|---|
| `--source {auto,exact,youtube,ytdlp,supadata,supadata-generate,kome}` | `auto` | `exact` never estimates; `supadata` requires `SUPADATA_API_KEY`; `supadata-generate` also requires `--limit`, refuses `--probe` and `CI`, and works only on known misses ([above](#the-generate-route---source-supadata-generate)). |
| `-c/--conference`, `--priority`, `--min-duration`, `--year`, `--min-year`, `--include-unknown-year`, `--limit` | — | Selection. |
| `--workers N` | `max(2, min(pool, 8))` on our-IP sources; `OFF_IP_WORKERS = 8` under `--source supadata`/`kome` | The `--help` text states both defaults. |
| `--retry-misses` | off | `select()` ignores `_misses.json`, so every miss in the selection is re-attempted (once per run: a miss recorded this run is skipped by later rounds). The file is still loaded whole and rewritten whole: entries outside the selection are kept, a retried id that now has a transcript is dropped, one that misses again gets the new `detail`. |
| `--probe` | off | One fetch per identity (+1 Supadata credit); exit 1 if nothing works. |
| `--proxy URL` (repeatable), `--proxy-file PATH`, `--proxy-cooldown MIN` (45), `--with-direct` | — | Pool. |
| `--min-delay` / `--max-delay` | 3 / 7 s | Per-request pacing on our-IP routes only. |
| `--retry-after MIN` | 0 | When every identity is blocked: sleep `max(this, pool.recovers_in())` and run another round. 0 = stop. Ignored with `--limit`. |
| `--max-rounds` | 24 | Cap on blocked rounds. |

Each round re-runs `select()` from disk, so an interrupted or blocked run is
resumed by repeating the command. `_misses.json` is rewritten after every
round and at exit. On success the script prints the follow-up:
`python3 sync_catalog.py && python3 build_index.py`.

### Transcript file format — `data/transcripts/<video_id>.json`

Written compact by `save()` (`:1212`):

| Field | Type | Meaning |
|---|---|---|
| `video_id` | str | YouTube id, also the filename. 48 ids begin with `_`; count by exact id, never by prefix. |
| `title`, `conference` | str | Copied from the talk record at fetch time (may drift from `talks.json` later). |
| `language` | str | The language of the text actually saved, as the route named it (`en`, `en-US`, `hi`, ... or `"und"`). Never guessed — with one exception: a `source: "kome"` record says `en` because kome names no track, not because one was read (module docstring, route 4). No such file exists in the corpus today. |
| `auto_generated` | bool | False only for a manual track via route 1; every other route reports True (`supa-gen` included). |
| `source` | `yt` / `ytdlp` / `supa` / `supa-gen` / `kome` / `infoq` | Route provenance. `supa-gen` = AI transcription of the audio (`--source supadata-generate`), not a caption track. |
| `timing` | `exact` / `estimated` | `estimated` = starts interpolated from word position (kome, infoq, an untimed `supa-gen` answer). Downstream deep links trust this field. |
| `word_count` | int | Sum of whitespace-split words over segments. |
| `segments` | list of `{start: float s, duration: float s, text: str}` | Rounded to 2 dp; duration floored at 0.5 s on the yt-dlp and Supadata paths; whitespace squashed. |
| `imported_from` | str, optional | Present only on files brought in by `import_kb.py`. |

### `tools/test_fetch_transcripts.py` — what it exists to catch

Runs `fetch_transcripts` against a faked `urllib.request.urlopen`, faked
`subprocess.run`, faked youtube-transcript-api listings and fake `Pool`
allowances, with `time.sleep` stubbed. It also imports `enrich.py` to check
`BLOCK_MARKERS`. Sections, in file order (`grep -n '^print("\\n--'`):

- proxy parsing/redaction; pool leasing (exclusive, least-used first, bench
  expiry actually elapses in real time for one check).
- `select()` year filter semantics and the priority/duration sort; InfoQ ids excluded.
- `fetch_one` route planning: auto stops at `yt`; block skips `ytdlp` but
  reaches `supa`/`kome`; `exact` re-raises a block and **never** returns kome;
  3 strikes drop route 1; a verdict after a block wins but carries the block;
  a Supadata `AccountError` reaches kome under `auto` and propagates (not a
  block, not a miss) under `exact`.
- Supadata response shapes: 200 short, 202 job polling, `failed` job, 206,
  string content, 401/402 (`AccountError`, retires route, not a miss, not a
  block), 5xx retried, 429 backoff + `Retry-After` + `RateLimited`, 404 per-video.
- yt-dlp and kome: timeouts, DNS, dead proxy, outages are `TransientError`;
  bot wall is a block; private/no-file is a video verdict; a kome success
  reports the assumed `en`, pinned so a change there is deliberate.
- Language handling: tag folding, `und`, Supadata asks-then-checks and
  re-requests at most once, `pick_and_fetch` reports the fetched language,
  `save()` keeps a foreign-only track and says so.
- `supadata-generate`: never planned under the other sources (whatever fails
  first), refused without `--limit`/key, with `--probe` or under `CI` before
  any request; `select_generate` (misses only, no members-only, no repeat of
  a generate failure); request shape, job polling, string content; each
  failure class; the ledger line and `generate_credits`; a whole run through
  `main()` (labels on disk, the miss detail, the ledger sum).
- `--retry-misses` through `main()`: a narrow `-c` retry keeps every other
  conference's entry in `_misses.json`, drops a retried id that now has a
  transcript, and keeps one that missed again with the new verdict.
- Full rounds against fake allowances: a pool multiplies yield, blocks are
  never misses, one dead IP does not stop the run, Supadata carries a round
  past a spent pool, credits running out mid-flight loses no talk, off-IP
  sources lease nothing.

Any change to a failure class, to `about_the_video`, to route ordering or to
`save()` should add a check here; the suite is the executable form of the
invariants above.

### `logs/`

Gitignored, hand-redirected output from local runs (`fetch-2026.log`,
`fetch-2026b.log` are the 2026-08-31 `--source supadata --min-year 2026` runs;
`build.log`, `sync.log`, `uitest*.log` are the follow-ups). Useful only as a
record of what a run printed; nothing in the code reads or writes them.

## How

Standard extraction (from `docs/STATE.md` handoff; ~5 min for a few hundred talks):

```bash
cd ~/git/ai-talks-universe/tools
source ~/.bash_profile        # exports SUPADATA_API_KEY and YOUTUBE_API_KEY; a
                              # non-login/tool shell does not read it and the run
                              # silently degrades to the free routes
.venv/bin/python fetch_transcripts.py --probe                       # 1 credit
.venv/bin/python fetch_transcripts.py --source supadata --min-year 2026 --workers 32 \
  && .venv/bin/python sync_catalog.py \
  && .venv/bin/python build_index.py
```

Then, before committing `data/`, `talks/` and the counts in `docs/GUIDE.md`/`docs/STATE.md`:

```bash
python3 -c "import json; [print(v['detail']) for v in json.load(open('../data/transcripts/_misses.json')).values()]"
python3 test_fetch_transcripts.py
cd uitest && node run.js && cd ..
```

Rules a model gets wrong without being told:

- **Use `tools/.venv/bin/python`, not `python3`.** The deps and the `yt-dlp`
  binary live in the venv; `ytdlp_binary()` looks beside the interpreter first.
- **`--probe` first, then name the route.** If the probe says the IP is
  spent, run `--source supadata --workers 32`; `--source exact` would pay a
  refused API call plus a yt-dlp subprocess per talk while holding the lease.
  `--source exact` is right only when the probe says a free route works and
  you would rather spend a sitting (~25-50 talks) than credits.
- **Chain `sync_catalog.py && build_index.py` onto the fetch.** A transcript
  not folded in is invisible to every surface; this has cost 276 transcripts
  sitting unseen for 39 minutes. See `catalog-sync.md` for what they do.
- **Never write a network verdict into `_misses.json`.** New exceptions
  default to "miss" via `about_the_video()`, so a new failure path must raise
  (or subclass) `BlockedError`/`AccountError`/`TransientError` explicitly and
  get a test. After a big run read every `detail` — each should be "no
  captions" (route 1 says "Subtitles are disabled for this video" when the
  uploader turned them off; Supadata says "no timed transcript") or a
  members-only 403.
- **Do not refetch the twelve `hi` talks.** Their only track is YouTube ASR
  misreading English as Hindi (`availableLangs: ['hi']`); every route returns
  the same bytes. Likewise, a rerun never upgrades `estimated` → `exact`;
  delete the file first if that is the intent.
- **Do not run `enrich.py`'s yt-dlp route and a free-route transcript run
  together** — same per-IP allowance (`docs/STATE.md` §"The quota"). Prefer the
  Data API for metadata.
- **Do not add the fetcher to CI or the weekly workflow.** GitHub's ranges
  are blocked outright, and `--source supadata` from a schedule would spend
  credits unattended.
- **Corporate/VPN egress lies to the probe.** Zscaler returned `BLOCKED —
  spent` for an IP that fetched 15,871 words minutes later with the proxy
  stopped; a datacenter range is also blocked hardest. Drop it before
  trusting a block verdict or the quota table.
- **Known hole, documented not fixed** (`docs/HISTORY.md` §"The bug list, worked" → "Still open, deliberately"): route 2 limits
  `--sub-langs` to `LANGUAGES`, so on an our-IP run a video whose only track
  is off-list is recorded as a miss ("no subtitles for the requested
  languages") — violating the "foreign-only captions are never a miss"
  invariant that routes 1 and 3 honour. `--retry-misses` with
  `--source supadata` is the way back for such entries.
- **Credits ≈ talks** on `mode=native` only; `supadata-generate` costs 2 a
  minute, so a 30-minute talk is 60 credits. Supadata charges nothing for a captionless video
  (206), so a budget needs no headroom beyond the selection count. Pro plan is
  3,000 credits/month; `docs/STATE.md` tracks the month's spend.

## Diagrams

Selective views of the behavior specified above; omitted fields and branches
remain defined by the detailed sections in this spec. Update the relevant
diagram with a change to that flow; keep rationale in `docs/ARCHITECTURE.md`.

### Route ladder diagram

```mermaid
flowchart TD
    S["one talk, one leased Egress<br/>(no lease at all for --source supadata / kome)"] --> R1
    R1["1. youtube-transcript-api<br/>exact · free · our IP"] -- ok --> SAVE
    R1 -- "blocked" --> SKIP["skip route 2:<br/>same IP, same allowance"]
    R1 -- "other failure<br/>(3 strikes → skip it in auto)" --> R2
    R2["2. yt-dlp, a different Innertube client<br/>exact · free · our IP"] -- ok --> SAVE
    R2 -- "blocked" --> R3
    R2 -- "other failure" --> R3
    SKIP --> R3
    R3["3. supadata.ai mode=native lang=en<br/>exact · 1 credit · their IP"] -- ok --> LANG
    R3 -- "failure" --> R4
    R4["4. kome.ai<br/>estimated · free · their IP<br/>never under --source exact"] -- ok --> SAVE
    R4 -- "failure" --> CLASS
    LANG{"came back in a<br/>language on LANGUAGES?"} -- yes --> SAVE
    LANG -- "no, but availableLangs<br/>offers one" --> RE["re-request once, one more credit"] --> SAVE
    LANG -- "no, and nothing on-list" --> SAVE2["save under its real language<br/>it has captions, so it is not a miss"]
    SAVE["data/transcripts/&lt;id&gt;.json"]
    CLASS["classify the last error<br/>(see below)"]
```

### Failure classification diagram

```mermaid
flowchart LR
    E["an exception from a route"] --> Q1{"is_block?<br/>429 / 'Sign in to confirm' from YouTube"}
    Q1 -- yes --> BLOCKED["<b>BlockedError</b> — a verdict on our IP<br/>bench this Egress for --proxy-cooldown<br/>retry the talk on another identity now<br/>never a miss"]
    Q1 -- no --> Q2{"AccountError?<br/>Supadata 401 / 402"}
    Q2 -- yes --> ACCT["<b>AccountError</b> — a verdict on our account<br/>bench nothing: no other IP has a fuller balance<br/>retire the route, end the round<br/>never a miss"]
    Q2 -- no --> Q3{"TransientError?<br/>5xx, timeout, dropped connection,<br/>a job that never finished, HTML at HTTP 200,<br/>RateLimited (429 from Supadata, honours Retry-After)"}
    Q3 -- yes --> TRANS["<b>TransientError</b> — no verdict at all<br/>bench nothing, end nothing<br/>the talk waits for a rerun"]
    Q3 -- no --> LOOK["<b>LookupError</b> — a verdict on the video<br/>no captions, 206, 404, members-only 403, job failed<br/><b>→ _misses.json</b>"]
```

### Egress pool diagram

```mermaid
flowchart TD
    subgraph pool["Pool — one Egress per identity: the direct connection plus each --proxy-file line"]
        E1["Egress: direct<br/>strikes · fetched · benched-until"]
        E2["Egress: proxy A"]
        E3["Egress: proxy B (benched)"]
    end
    W1["worker 1"] -- "acquire → exactly one worker per identity" --> E1
    W2["worker 2"] --> E2
    W3["worker 3"] -. "everything usable is leased: wait" .-> pool
    OFF["--source supadata or kome:<br/>uses_our_ip() is false, so<br/>no lease, no --min-delay pacing,<br/>--workers is real parallelism"] -.-> W1
```
