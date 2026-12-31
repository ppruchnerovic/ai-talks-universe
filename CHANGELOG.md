# Changelog

User-visible changes, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). There are no version
numbers: the corpus is continuous, so entries are dated. The detailed,
session-by-session record with numbers and provenance is
[`docs/HISTORY.md`](docs/HISTORY.md).

## Unreleased

### Added
- 1,602 talks from 2026. Five new conferences: [un]prompted, SGLang Summit,
  ODSC AI, All Day AI (Anaconda) and The Pragmatic Summit. The 2026 editions
  of nine tracked ones: AWS re:Invent, PyTorch Conference, KubeCon (North
  America and China), OpenAI DevDay, GitHub Universe, NVIDIA GTC, SANS AI
  Cybersecurity Summit (fall), OWASP Global AppSec and YC Startup School.
  1,259 of them have a transcript. 28 talks from KubeCon + PyTorch China have
  no captions, and 315 less relevant ones were left without on purpose.
- `refresh_report.py` lists conferences that are read only from playlists and
  whose newest edition is over a year old, so a missing new edition is noticed.
- 124 new talks from 2026, all with a caption track, and transcripts for the
  41 talks from 2026 that had none (39 by paid audio transcription). Among
  the conferences tracked before, only the 18
  members-only GOTO talks are still without one.
- `tools/test_contracts.py`: the couplings between tools and their consumers
  as checks. Every flag `SKILL.md` cites is in the tool's `--help`; the output
  strings and `--json` keys it describes appear when `query.py` and
  `excerpt.py` run on a few committed talks in a temporary directory (no
  `data/talks.db` is built); `query.py --json` is a bare array; every
  per-talk key `index.html` reads is in `search-meta.json` and the reverse,
  shard postings name real talks, the manifest lists exactly the shard files;
  and every path `assemble_site.sh` copies exists and covers what the page
  fetches. A failure names the file to edit. `verify.py` runs it by glob.
- `fetch_transcripts.py` guards, each replacing a rule in
  `specs/transcripts.md`: it exits with the reason on every route and
  `--probe` when `CI` or `GITHUB_ACTIONS` is set; it re-execs into
  `tools/.venv/bin/python` (once) when `yt_dlp` is not importable; a
  `_misses.json` entry can only be a read-only `Miss`, built by `Miss.of()`,
  which raises for a blocked, account or transient error, a transport failure
  (a truncated read, a reset) or an HTTP 402 anywhere in the exception's chain
  (a raw 402, a truncated kome answer and a missing yt-dlp used to be recorded
  as "no captions"); and a run that wrote a transcript prints the
  `sync_catalog.py && build_index.py` follow-up, with the `cd` it needs, even
  when it was interrupted or failed.
- `tools/verify.py`: one command for every offline check, in order and
  stopping at the first failure: `ruff`, `check_registry.py`,
  `check_specs.py`, every `tools/test_*.py` by glob, a `talks.db`
  determinism check on a fixture, `refresh_docs.py --check`, and on a clean
  tree a rebuild that must leave `git status` empty (it catches hand edits to
  `talks.json` and `talks/`, and a nondeterministic build). Each failure
  prints the rule and why. `tests.yml` runs `verify.py --ci` (no `talks.db`)
  instead of its own step list, and `refresh_local.sh` runs `verify.py`
  instead of its suite loop.
- `build_index.py --no-sqlite`: builds only the browser half,
  `search-meta.json` and `tindex/`, byte-identical to a full build's, and no
  `talks.db`; a `talks.db` already in the output directory is deleted, since
  it came from another build. For CI, which never builds the database.
  `tools/test_build_index.py` checks it against a full build on a four-talk
  corpus and runs in `tests.yml` and `refresh_local.sh`.
- `fetch_transcripts.py --video ID` (repeatable): only the named videos are
  candidates, on every source. It narrows the other filters and never widens
  them; an id not in the catalogue stops the run before any request. A paid
  `supadata-generate` run uses it to buy exactly the talks the maintainer
  approved.
- `fetch_transcripts.py --source supadata-generate`: an opt-in, paid route
  that has Supadata transcribe the audio of a talk whose uploader turned
  captions off (`mode=generate`, 2 credits a minute). Files say
  `source: "supa-gen"`, `auto_generated: true`, and `timing: "exact"` when
  every segment of the answer has an offset, else `"estimated"`. It runs only
  when named, only with `--limit`, never under CI or `refresh_local.sh`, and
  only on talks `_misses.json` already lists with a known runtime (never
  members-only ones; a talk whose generate already failed only with
  `--retry-misses`, which pays again). A failure on the video becomes a miss
  "supadata generate failed: …"; a paid request is never resent after an
  unclear failure, an accepted job is cached and resumed rather than bought
  twice, and each run's spend (the larger of Supadata's billing header and
  the runtime estimate; a 206 only its header) is appended to the monthly
  credit ledger. A generate run takes one talk at a time. No credits were
  spent adding it.
- 2026 transcript misses retried on the free YouTube route: six talks now
  have captions (Devoxx 2, NDC, Open Source Summit, MCP Dev Summit, USENIX
  Enigma). The other 53 have captions turned off by the uploader; 52 of them
  stay in `_misses.json` with that detail, and the 53rd is the QCon AI talk
  below. No official site except InfoQ publishes
  transcripts an anonymous client may fetch; `ai-conferences.md` records what
  each one offers. A QCon AI talk that InfoQ retitled for YouTube is now one
  talk with InfoQ's transcript, through a hand-checked alias in `infoq.py`.
- Three more agenda adapters in `agenda.py`, all by exact title: the TMLS 2026
  speaker cards for MLOps World / TMLS (50 talks seeded), any pretalx event for
  PyData's 2026 schedules (the channel's " | Pydata London 26" tag, which keeps
  an upload to that event, "Keynote - " and a checked "Names - " prefix are
  stripped) and AI Engineer's `sessions.json` (the " — Name, Company" byline is
  checked against the session's speakers and their companies from
  `speakers.json`). PyData (129 talks seeded) and AI Engineer (263) match
  fewer than half of their agenda sessions, because the corpus holds only
  part of those agendas; they are seeded on the maintainer's answer, by exact
  title. The 2026 speaker gap falls from 1,282 to 1,176 talks. Code with Claude, AI Dev, WeAreDevelopers, OWASP GenAI, SANS and
  LangChain Interrupt have a written reason in `ai-conferences.md` instead.
- A Sched adapter in `agenda.py`, shared by KubeCon EU 2026, Open Source
  Summit NA 2026 and MCP Dev Summit NA 2026. It checks an upload's
  " - Names, Company" byline against the session's speakers and the companies
  printed on the agenda, and keeps each event to its own playlist. Most of
  these uploads carry a title cut with "..." before a short speaker list; such
  a title may match the start of its session's agenda title when every name
  after "..." is one of that session's speakers (the full name or "First L"),
  each a different one, and no other session or upload competes. Seeded:
  KubeCon EU 2026 (120 talks), Open Source Summit NA 2026 (64) and MCP Dev
  Summit NA 2026 (61); the 2026 speaker gap falls from 1,396 to 1,282 talks.
  Black Hat has no adapter; the reason is in `ai-conferences.md`.
- Speakers from three more agendas: AI Council 2026 (76 talks), Ray Summit 2026
  (11, from the vLLM track's schedule and the featured speakers; no full agenda
  survives) and AI DevCon (Tessl) 2026 (54, from both Sessionize events,
  through an adapter for any Sessionize event). A stripped " | Company" suffix
  must name a session speaker's company, and an agenda that links a recording
  rejects any other video with the same title. For Tessl's uploads the matcher
  also reads a "Speaker: Title" byline and titles that YouTube cut at 100
  characters: a cut edition suffix is stripped, and a cut title may match the
  start of its own speaker's agenda title when exactly one session qualifies
  and no other upload competes for it; a title whose cut suffix survives is
  matched exactly only. Seed entries from a second agenda page (Tessl's London
  event, Ray Summit's vLLM page) name that page as `session_page`.
  The 2026 speaker gap falls from 1,507 to 1,396.
- Speakers from a conference's own agenda: `tools/agenda.py` matches agenda
  sessions to the corpus's talks by exact title and writes the stated speakers
  into a seed, leaving anything ambiguous unmatched. A seed adds
  names and never removes one, and a rerun never drops a talk the seed
  already holds: it is kept as it was and listed in the report. First run:
  73 more talks of The AI Conference 2026 carry their speakers (82 sessions
  matched and seeded), and the mis-guessed speaker "Startup Showdown" gives
  way to the session's eleven names.
- Where each conference with a speaker gap publishes its 2026 agenda, and
  whether its robots.txt and terms allow reading it (`ai-conferences.md`).
- A 2026 coverage table in the daily refresh report and pull request: per
  conference, the talks without speakers and without a transcript, the
  transcript gap split into `miss`, `members-only` and `pending`.
- AI DevCon NYC 2026 (Tessl / AI Native Dev): its unlisted sessions playlist
  is now a registered source, so talks absent from the channel page are read.
- Shared `ai-conference-talks` skill discovery for Codex and Gemini CLI,
  alongside Claude Code, Copilot and OpenCode; agent setup and fallback guidance.
- MIT licence for the code and a CC BY 4.0 notice for the curated data
  (`DATA-NOTICE.md`), with a takedown route.
- `CONTRIBUTING.md`, code of conduct, security policy, issue and pull request
  templates, this changelog.
- A tests workflow: the registry check, the eight offline suites and `ruff`
  on every push and pull request.
- `AGENTS.md` as the entry point for AI agents, pointing at the spec map.
- `tools/refresh_local.sh`: the whole refresh, transcripts included, run
  daily by a systemd user timer on the maintainer's machine and delivered as
  a pull request with the coverage report.

### Changed
- One short `AGENTS.md` is the only agent entry point: the skill pointer
  first, then the task-to-spec routing table and the repo-wide rules, both
  moved in from `specs/README.md`. The separate Claude Code pointer file is
  gone; Claude Code loads `AGENTS.md` itself.
- `tools/refresh_local.sh` runs the same checks as CI, now through
  `tools/verify.py` (before that it skipped `test_agenda.py`); checks the `gh` login for `github.com` only, so a
  `GH_TOKEN` next to a keyring login no longer stops the run; and titles its
  commit and pull request `chore(refresh): refresh the catalogue <date>`.
- Eleven 2026 talks whose uploaders turned captions off now have
  transcripts, bought with `--source supadata-generate` on 2026-12-10 (622
  credits, the maintainer's choice of 11 of 52; exact timings, `source:
  "supa-gen"`). The 2026 transcript gap is 59: 41 misses left unbought, 18
  members-only.
- Refresh the catalog on 2026-10-19: 466 new talks and 431 new transcripts;
  rebuild the search indexes for **10,473 talks and 4,042 transcripts**.
  `docs/STATS.md` is regenerated on the new corpus. Every 2026 talk again has
  a transcript or a recorded reason it cannot have one.
- Refresh the catalog on 2026-09-26: 176 new talks and 174 new transcripts;
  rebuild the search indexes for **10,007 talks and 3,611 transcripts**.
- The corpus documentation follows the 2026-09-14 refresh: **9,831 talks,
  3,437 transcripts**, 53 conferences. `docs/STATS.md` is regenerated
  throughout, `docs/STATE.md` carries the new coverage, index sizes and
  credit ledger, and `docs/HISTORY.md` records the run.
- The weekly GitHub Actions refresh is gone; it had no keys, so it could
  enumerate but never enrich or transcribe.
- The README is now a landing page. The long-form guide moved to
  `docs/GUIDE.md`, alongside `ARCHITECTURE`, `STATE`, `STATS`, `TODO` and
  `HISTORY`.

### Fixed
- `fetch_transcripts.py`: five more retryable failures no longer become
  permanent entries in `_misses.json`: a Supadata 200 whose `content` is empty
  but not a list, a failed Supadata job or a yt-dlp error whose wording does
  not say the video has no captions, a generate answer that clearly names an
  error on Supadata's side, and a truncated kome answer (`hasMore`).
- `fetch_transcripts.py`: a non-numeric timing in any supplier's answer
  (Supadata, generate, json3) and a Supadata 202 without a job id are
  retryable errors, no longer permanent entries in `_misses.json`; so are
  youtube-transcript-api's client-side failures (unparsable page, PO token,
  consent or cookie), a kome answer without a transcript and a 4xx on a
  Supadata job URL, a Supadata answer without content and a yt-dlp run
  killed or failing silently. `about_the_video` now records a miss only
  for a recognised verdict; anything unclassified stays retryable; the
  follow-up `cd` is shell-quoted. `test_contracts.py` compares every
  `search-meta.json` field with `talks.json` (category, edition, tags,
  published date, site, link and the clipped description too).
- Docs: the secrets location is stated correctly everywhere (`~/.bash_profile`
  for interactive shells, `~/.config/ai-talks-universe/env` for
  `refresh_local.sh` and its timer); commits follow Conventional Commits
  (checked by the maintainer's agent hook, not a repo hook);
  `specs/publishing.md` no longer opens with the removed weekly bot.
- Fully Connected (Weights & Biases): W&B moved its talks to CoreWeave's
  YouTube channel, which is now the registered source; the 49 talks a refresh
  would have dropped stay, and six new Fully Connected talks are in.
- A catalogue refresh no longer deletes most of a source's talks because its
  channel suddenly lists far fewer videos: it keeps them, marks the source
  stale and says so in the log.
- `supadata-generate` saves an exact answer's segments in time order
  (seam fragments came back up to 24 s early in 9 of the first 11 talks; the
  11 files were re-sorted offline). HTTP 407/408 are transport failures, not
  misses, and keep a polled job's id; a 202 without a job id is transient,
  not "no speech", and a rerun does not buy that talk again.
- `fetch_transcripts.py --retry-misses` no longer rewrites `_misses.json`
  with only the run's own misses: a narrow `-c` retry wiped every other
  conference's recorded misses. The file is now always loaded and written
  whole.

## 2026-09-06

### Changed
- Catalogue refresh: 749 new talks and 235 new transcripts; the 2026 scope is
  fully transcribed again.
- Talks that fall past a channel's `first: N` window are kept rather than
  dropped when the channel stops naming them.

## 2026-09-02

### Added
- InfoQ route: QCon and InfoQ Dev Summit presentations with their hand-edited
  transcripts, read from infoq.com at its crawl delay.
- Topic facet: fifteen per-talk topics in the browser and the CLI
  (`--topic`), crossing with the conference type (`--category`).
- Search enrichment in both rankers: whole-description postings, synonym
  groups, field filters, exclusions, `OR`, prefixes.
- Optional semantic layer (`tools/install_semantic.sh`) fused into
  `query.py` by reciprocal rank.
- Only what the browser fetches is published to GitHub Pages.

## 2026-09-01

### Added
- Seven conferences.
- `excerpt.py`: the passages of a talk that answer a question, with a budget.
- The Claude Code skill rewritten around a retrieval ladder.

### Changed
- Corpus floor set to 2023; the security conferences keep their back
  catalogue.

## 2026-08-31

### Added
- First public corpus: registry, enumeration, enrichment, transcript fetcher
  with four routes, SQLite and browser indexes, static search page, weekly
  refresh workflow.
- WeAreDevelopers World Congress 2026 imported from a seed file.

### Changed
- The weekly refresh proposes a review branch instead of committing to
  `main`, after a throttled run overwrote good records.
