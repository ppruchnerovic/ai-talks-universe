# Transcripts — the paid generate route (`--source supadata-generate`)

Split out of [transcripts.md](transcripts.md) (route ladder, the four failure
classes, the file format, the code map with line numbers), which this spec
builds on. Plan S7 (`plans/coverage-speakers-transcripts.goal.md`).

## What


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
  no lease is taken and `--min-delay` does not apply; `_gen_pace` still
  spaces the generate requests (below).
- **One talk at a time** (`run_generate` always uses `run_serial`, whatever
  `--workers` says, and says so): a paid job is minutes of waiting either
  way, and a serial run keeps every verdict reached before a Ctrl-C and
  cannot send a request after another worker's 401/402 retired the route.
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
  as `select()`. **`--video ID`** (repeatable) narrows the run to the named
  videos, so a paid run buys exactly the talks it was approved for; it never
  widens these rules (a named members-only video or a talk that is not a miss
  is still not sent), and an id not in the catalogue stops the run before
  any request.
- **Time order:** an exact answer's segments are stably sorted by start
  before saving. Generate answers carry seam fragments whose offset is
  earlier than the segment before them (9 of the first 11 talks, up to 24 s
  back, often repeating a few words); sorting puts each where it was spoken
  and drops no words.
- **Transport statuses:** HTTP 407 (a proxy wants credentials) and 408 (the
  server timed out waiting for the request) are retried like a 5xx on
  submission and polling and end transient: never a miss, never "job is
  gone" (which would drop the cached job id and pay again). A 202 without a
  job id is counted as charged and transient, not "no speech", and leaves an
  empty `jobId` in the job cache: a later run refuses to submit that talk
  again and names the cache file, so paying twice takes deleting the entry.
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
  drops it (`_gen_jobs_prune(fresh)`) only once the transcript file exists or
  *this run* recorded a `supadata generate failed: ` verdict for it (an older
  generate miss proves nothing about a job a `--retry-misses` run has just
  paid for). A rerun polls a cached job instead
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
  same time can both submit one talk, and one run's whole-map write of
  `_misses.json` can overwrite the other's; a transcript write cut short by
  a crash leaves a partial file that hides the talk.
- **Failure classes:** a job `failed`, 206, a 4xx on the submission other
  than 401/402/429, a missing or empty transcript →
  `LookupError("supadata generate failed: …")`, a miss with that detail
  (replacing the old one). The exception is a failed job, or a 200 without
  content, whose error clearly names their side (`SERVICE_ERROR_RE`: internal
  error, try again, timeout): `TransientError`, the job id is dropped, and a
  later run may pay for the talk again. Wording nobody recognised stays a miss
  here, unlike on the native route, because a retry is paid by the minute.
  401/402 → `AccountError`, retires the route (and
  ends the run); 429 past the backoff → `RateLimited`; 5xx ×4, timeouts, HTML
  at 200, a truncated or undecodable body (`http.client.IncompleteRead`,
  `UnicodeDecodeError`, on the native route too), a job still running after `GEN_JOB_DEADLINE` (60 min) →
  `TransientError`. None of those three is ever a miss.
- **Ledger:** every request Supadata accepted (200 or a 202 job), or that may
  have been accepted (its answer never arrived), is charged in
  `~/.config/ai-talks-universe/credits-YYYY-MM.log` (the directory of
  `$ATU_ENV_FILE` if set, as in `refresh_local.sh`) as one `YYYY-MM-DD N` line
  per run, N = Σ max(`ceil(duration_s / 60) × 2`, the `x-billable-requests`
  header) over those talks (`duration_s` from `talks.json`); a 206 (no
  transcript generated) counts only its header (`_gen_header_only`), so a
  206 with none costs nothing. Written first in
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
.venv/bin/python fetch_transcripts.py --source supadata-generate --min-year 2026 --limit 2 \
    --video VIDEO_ID --video VIDEO_ID
python3 sync_catalog.py && python3 build_index.py
```

## Where

| Path | What |
|---|---|
| `tools/fetch_transcripts.py` | `GENERATE` … `_gen_header_only` (constants), `generate_credits`, `ledger_path`, `record_spend`, `_gen_pace`, the job cache (`_gen_job_get/_set/_try`, `_gen_jobs_prune`), `_gen_submit`, `_gen_poll`, `fetch_supadata_generate`, `_route_supadata_generate`, `video_wanted`, `select_generate`, `run_generate`; line numbers in `transcripts.md`'s code map. |
| `tools/test_fetch_transcripts.py` | The `supadata-generate` sections and the S7 repair sections at the end of the file: never under other sources, refusals, selection, HTTP shapes, the failure classes, the ledger, a whole run through `main()`, and every review finding as its own check. |
| `~/.config/ai-talks-universe/credits-YYYY-MM.log` | The month's credit ledger, shared with `refresh_local.sh` (outside the repo). |
| `~/.cache/ai-talks-universe/supadata-generate-jobs.json` | Accepted jobs not yet on disk (outside the repo). |
