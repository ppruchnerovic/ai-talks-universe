# Long-running task: close the speaker and transcript gaps for 2026

You are working in `~/git/ai-talks-universe`. Start by reading `AGENTS.md` and
then `specs/README.md`. Then read the specs for every domain you touch:
`data-model.md` (speaker derivation, seeds), `catalog-sync.md` (sources,
seeds, `import_kb.py`, adding a conference), `transcripts.md` (route ladder,
failure classes, quota, credits) and `publishing.md` (verification order, the
docs numbers, git conventions). The specs are the source of truth. If you
change behaviour, fix the spec in the same commit.

## Goal

Every 2026 talk in the corpus should have (a) its speakers and (b) a
transcript, or a recorded, honest reason why it cannot have one. When YouTube
lacks the data, take it from the conference's official website. Make the
check run every time, so new gaps show up automatically.

## Where things stand (measured 2026-11-09, re-measure, do not trust)

Re-measure from `data/talks.json`, `data/transcripts/` and
`data/transcripts/_misses.json` (do not quote counts from memory, see
`AGENTS.md`). On 2026-11-09, out of 4,133 talks from 2026:

- **No speakers: 1,580 (38%).** Largest gaps: the-ai-conference 177/192,
  ai-devcon-tessl 162/207, qcon-infoq 126/152, black-hat 107/118, kubecon
  95/152, ai-engineer 90/915, pydata 90/251, ai-council 88/94, ray-summit
  85/103, code-with-claude 59/59, mlops-world-tmls 58/60, owasp-genai 56/84,
  wearedevelopers 52/444, ai-dev-deeplearning 47/47.
- **No transcript: 78.** All are recorded in `_misses.json`.
  the-ai-conference has 43 (no captions on YouTube at all). goto has 18
  (members-only HTTP 403, so these cannot be fetched: leave them). The
  remaining 17 are scattered one or two per conference.
- Speakers today come only from a seed or InfoQ (used as given), or are
  parsed out of the title and description (`speakers_from_description`,
  `speakers_from_title` in `sync_catalog.py`). Nothing reads a conference
  website's agenda except `import_kb.py` (WeAreDevelopers seed) and
  `infoq.py`.

## Work, in order. Each step is its own branch and PR

### 1. Coverage check (do this first; it measures everything after it)

- Add a coverage report: for each conference, how many 2026 talks lack
  speakers, how many lack transcripts, and the split of those gaps by
  reason (miss, members-only, pending).
  Either extend `refresh_report.py` or add a small tool. If you add a script
  to `tools/`, name it in a spec, because `check_specs.py` enforces that.
- Wire it into `tools/refresh_local.sh` so the daily refresh PR body shows it.
  It must stay offline and deterministic.
- Tests for it, and a spec entry (`publishing.md` or `catalog-sync.md`).

### 2. Speakers from official websites

- For each conference with a large speaker gap, open its `site` from
  `conferences.json` and find where the agenda lives. Use `playwright-cli`
  when it is rendered by JavaScript. Look for a JSON/API endpoint first
  (Sched, Sessionize and many custom sites have one), and fall back to
  HTML. Record what you find in `ai-conferences.md`.
- Build agenda adapters that write **seeds** (`data/seeds/<name>.json`,
  the format in `data-model.md`), the way `import_kb.py` does for
  WeAreDevelopers. Seeds already override speakers guessed from titles. Share
  one adapter between sites on the same platform (Sched: KubeCon, LF AI,
  MCP Dev Summit; check the others).
- Match agenda sessions to YouTube talks by normalised title (and
  speaker/date where it helps). Report unmatched sessions and unmatched
  talks for each conference. Never guess a match: a wrong speaker in a seed
  goes straight into a field that both rankers weight 4x (`data-model.md`).
  Each adapter needs a test with a saved fixture of the agenda (no network
  in tests).
- Order: the-ai-conference, ai-devcon-tessl, ai-council, ray-summit,
  black-hat, kubecon/lf-ai-dev/mcp-dev-summit (Sched), code-with-claude,
  mlops-world-tmls, owasp-genai, ai-dev-deeplearning, pydata, then the rest.
  qcon-infoq should already get speakers through `infoq.py`. Find out why
  126 still have none before you add anything.
- Collection is scoped to 2026 (`specs/ARCHITECTURE.md`): only fetch and
  match 2026 editions.
- Be polite to the sites: cache responses on disk, use the honest
  client UA the repo already uses, and keep the request rate low.

### 3. Transcripts for talks YouTube has no captions for

- First retry the misses on the free route, now that `--retry-misses` is safe
  (fixed by PR #27, now merged): `tools/.venv/bin/python fetch_transcripts.py
  --source youtube --retry-misses --min-year 2026`. Captions sometimes
  appear after upload. Check the `detail` of each miss afterwards.
- For each conference with transcript misses (the-ai-conference first),
  check whether its official site publishes transcripts. If one does, add a
  route modelled on `infoq.py` (`timing: "estimated"` unless the site gives
  timestamps).
- For talks still without one, add an opt-in transcription route behind an
  explicit `--source` value. It must never run under `auto`/`exact` and never
  in CI or `refresh_local.sh`. It must be labelled honestly in the file
  (`source`, `auto_generated: true`; the timing as the route actually
  provides it). Follow the four failure classes in `transcripts.md` and add
  checks to `test_fetch_transcripts.py`.
  **Route: Supadata `mode=generate`** (AI transcription from the audio,
  through the same `SUPADATA_API_KEY`). Check Supadata's current docs for
  the request shape, async job handling and the price per video or minute
  before you write it. Expose it as `--source supadata-generate`. Cap
  every run with `--limit` and log the spend in
  `~/.config/ai-talks-universe/credits-YYYY-MM.log` (same ledger format as
  the native route). Record `source: "supa-gen"` (or a similarly distinct
  value; update `data-model.md`/`transcripts.md` and any reader of
  `source`). Use `timing: "exact"` only if the response really carries
  per-segment timestamps.
- Skip goto's members-only talks. They stay as misses.

## Hard rules (from the repo; breaking these has cost this project before)

- Use `tools/.venv/bin/python` for fetchers. Run `source ~/.bash_profile`
  first so the API keys are set. Run `--probe` before any transcript run.
- Chain `sync_catalog.py && build_index.py` after any data change. Run both
  twice and confirm `git status --porcelain` is unchanged (byte-identical).
- Never put a network failure into `_misses.json`. Never commit
  `talks.db`, `_site/`, `data/embeddings/` or a venv. Secrets stay in env
  vars only.
- After data changes, run `tools/refresh_docs.py`. Then run the full order
  in `publishing.md` §"Verifying a change": `check_registry.py`,
  `check_specs.py`, the 8 offline suites, `ruff`, and `cd tools/uitest &&
  node run.js` (read the skip count).
- Git: branch `<type>/<kebab-desc>`, Conventional Commit subjects ≤72 chars,
  no AI trailers (a hook enforces this). PR body: Summary / Changes /
  Testing, following `.github/PULL_REQUEST_TEMPLATE.md`. Do not merge your
  own PRs. Add a `CHANGELOG.md` entry under *Unreleased*.
- Stop and ask before spending more than 300 Supadata credits in a day, or
  before scraping any site whose terms or robots.txt forbid it.

## Done when

- The coverage report runs in the daily refresh and its numbers are in each
  PR.
- Every conference in the speaker-gap list has an adapter, or a written
  reason in `ai-conferences.md` why its site has no usable agenda.
- Every 2026 transcript miss is either fetched or has a `detail` that is
  a fact about the video (members-only, removed, or Supadata
  generate failed on it).
- `docs/STATE.md`'s state table and the `refresh_docs.py` numbers reflect
  the new coverage. A short dated write-up goes into `docs/HISTORY.md`.
