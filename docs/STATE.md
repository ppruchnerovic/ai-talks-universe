# State and handoff

Where the corpus and the tools stand today, and how to run the next collection
without repeating a mistake this repo has already made. It is meant to stay
short. The index of the other documents is in the root `README.md`; an AI
agent starts at `specs/README.md` instead, and `specs/transcripts.md` distils
the handoff and quota sections below.

Built by porting an earlier, private WeAreDevelopers talk knowledge base
(built against the congress agenda API; not published) onto a different and
harder data source. The search machinery — SQLite FTS5 + a sharded browser
index, passage-level co-occurrence ranking, the transcript fetcher's routes and
quota handling — is that design, carried over deliberately. What is new here is
the catalogue layer, because there is no agenda API.

## Where things stand

| Piece | State |
|---|---|
| Registry (`conferences.json`) | Done. **58 conferences, 125 sources** — 113 YouTube listings, eleven `"type": "videos"` seeds and one `"type": "infoq"` source — mirrored from `ai-conferences.md`, whose 59 blocks cover them (*QCon AI* and *InfoQ Dev Summit / QCon* both feed `qcon-infoq`); `check_registry.py` passes, and its "113 sources" counts the YouTube listings only. Seven conferences added 2026-09-01, see *The seven conferences added on 2026-09-01* in `HISTORY.md`; five more, and the 2026 editions of nine tracked ones, added 2026-12-31, see *The missing 2026 editions* there. |
| Enumeration (`sync_catalog.py`) | **18,995 videos** cached in `data/catalog/`, **10,249 surviving YouTube talks** plus **224 InfoQ-only presentations**, **10,473 in the corpus** after the 2026-10-19 refresh. Added 466 talks, dropped none. One listing returned nothing: the Weights & Biases channel `@WeightsBiases/videos` (feeding `fully-connected-wandb`) now answers 404, so its 305 cached videos stay but nothing new arrives until the registry points at the channel's new address. See *The refresh of 2026-10-19* in `HISTORY.md`. |
| Speakers | **6,553 of 10,731 (61%)** on 2026-12-10, after the agenda seeds of plan S2-S5 and the merge with PR #30; of the 4,137 talks from 2026, **2,957 have speakers and 1,180 do not** (`refresh_report.py`). It was 5,994 of 10,473 (57%) after the 2026-10-19 refresh. Speaker extraction rules and their history are recorded under *Review of 2026-09-02* in `HISTORY.md` and covered by `test_speakers.py`. |
| Enrichment (`enrich.py`) | **10,082 of 10,473 talks have descriptions; 6,412 have tags; all have years and publication dates.** The 2026-10-19 refresh enriched 466 records via the Data API, none unavailable. Earlier whole-catalog enrichment is recorded under *The refresh of 2026-09-06* in `HISTORY.md`. |
| Per-talk markdown | Done. 10,473 files, regenerated from `talks.json` on every sync. |
| Search indexes (`build_index.py`) | Rebuilt 2026-10-19, after the second fetch: **1,815,265 passages**, SQLite FTS5 database **489.1 MiB** (schema version 6); browser index **56.9 MiB in 724 shards**, **64,037 stems**, 43,344 in descriptions. `search-meta.json` is **5.96 MiB, 99% of its 6 MiB trigger** — 39,598 bytes under it, so the next refresh that adds a few hundred talks will cross it. Two offline derive/build passes produced identical SHA-256 hashes for every changed file. Description clips remain at 150 characters; the crossing should move descriptions out of the initial payload rather than halve again, per `specs/search-browser.md`. |
| Topics | **8,528 of 10,473 talks carry at least one of fifteen topics**; 1,945 have none (90 of those have no description). Keyword rules in `atu.TOPICS` use title, tags and description, never the transcript; channel boilerplate is stripped first. See *The topic facet — built* in `HISTORY.md`. |
| CLI (`query.py`) | Done, and its ranking was rebalanced — see *Design decisions* in `ARCHITECTURE.md`. Rewritten 2026-09-02 around a gate on content words with progressive relaxation (*Review of 2026-09-02*, section C). Enriched the same day — see *Search enrichment* in `HISTORY.md`: column filters fixed (`title:` `speakers:` `{title tags}:` `transcript:`), colour only on a TTY, `--speaker`, `--sort`, duration and date filters, `--max-year`, `--exact-timing`, `--explain`, `--fields`, `--md`, `--random`, `-word`, `--facets`, `--per-conference`/`--per-year`, synonym groups, duplicate collapse `(also: …)`, `--excerpt`, and `--semantic`/`--no-semantic` (auto: on when the optional layer is installed, silent otherwise). `--topic`/`--list-topics` and the category-as-conference-type rename came in from *The topic facet* and *Category becomes conference type*, same day. |
| Excerpting (`excerpt.py`) | Done, 2026-09-01. Windowed passages instead of whole transcripts; **100% of the passages `query.py` ranks survive, on 17% of the words**. Since 2026-09-02: `--quotes` (~30 tokens a quote), `--outline` (~17 a two-minute bucket), `--at SECONDS`, `--words`/`--total-words`, `--full`, `--json`; notes in the output, not stderr. Costs measured in *Search enrichment* in `HISTORY.md`. |
| Semantic layer (`semantic.py`, optional) | Built 2026-09-02, **not committed** — `data/embeddings/` is derived and gitignored like `talks.db`, and installed only by `tools/install_semantic.sh [--chunks]` (196 s cold, 133 MB venv + 30 MB model, no torch). model2vec `potion-base-8M` over every talk and 176,573 transcript windows; `query.py` fuses it by union + reciprocal rank when present and is unchanged when absent. Talk-level only; the browser has no semantic layer. See *Search enrichment* in `HISTORY.md`. |
| Browser UI (`index.html`) | Done. Conference / conference type / topic / year facets with counts, speaker filter, length bucket, passage-level ranking. Since 2026-09-02: queries and index share one Porter stemmer, descriptions are searched whole through the shards, relaxation says which word it dropped, highlighting is token-exact on stems, `~12:34` for interpolated moments (*Review of 2026-09-02*, section E); then field syntax `title:` `speaker:` `conf:` `year:` `transcript:`, `-word`, phrase gate, OR and synonym groups, `prefix*`, duration sorts, "spoken only", the said-together / full-description / transcript-language badges, Markdown/CSV export, copy link, `j`/`k` (*Search enrichment*). 61 KB, no build step. |
| Browser UI tests (`tools/uitest/`) | **227 checks over 9 suites, 0 failing, 1 skipped** on 2026-10-19, after `suite-moments.js` learned to page through "Show more" to the talk it picked — see *The refresh of 2026-10-19* in `HISTORY.md`. The skipped fixture needs a description over 280 characters and none of the display clips is. The suite covers search, facets, controls, transcript moments, ranking agreement, accessibility, resilience and the assembled site. |
| Excerpt tests (`tools/test_excerpt.py`) | Done. **57 offline checks** over window selection and merging, the sentence splitter behind `--quotes`, the outline buckets, `--at` parsing — no corpus, no network, 0.1s. |
| Other offline tests | `test_query.py` (75: the parser, column filters, exclusions, synonyms, id resolution, `--topic`/`--category` resolution, the fusion helpers), `test_topics.py` (509, the topic rules, one check per boundary), `test_semantic.py` (60 without the layer, on the standard library: staleness, reciprocal-rank fusion, the pool mapping; its end-to-end block skips when the layer is absent), `test_infoq.py` (61, the fold-in and, since 2026-09-06, `merge_source`'s null-channel and recency-cap rules), `test_speakers.py` (20, every speaker shape and the false positives), `test_refresh_report.py` (52, the 2026 coverage table: the three gap reasons, sorting, totals, the year filter, determinism), `test_agenda.py` (368, the agenda matcher: exact titles, near misses and ambiguous duplicates left unmatched, the 2026 scope, the seed writer, the override of a channel-listed video, the eight adapters (The AI Conference, Sessionize, AI Council, Ray Summit, Sched, TMLS, pretalx, AI Engineer) on saved pages, the byline and edition guards of the Sched adapter and its rule for titles cut with "..." before the speakers, the company and video-id guards, the three tessl title rules and the start-of-title exception for titles YouTube cut at 100 characters, a rerun that keeps every entry the seed already holds), `test_stem.py` (5: both stemmers over all 104,061 corpus tokens; skips its node half if node is missing). All green. |
| 2026 coverage (`refresh_report.py`) | First measured 2026-11-10, from the table `refresh_report.py` now appends to every refresh report: of **4,133 talks from 2026** over 35 conferences, **1,580 have no speakers (38%)** and **77 have no transcript**: 59 recorded misses (43 of them the-ai-conference, no captions on YouTube), 18 members-only (all goto), 0 pending. Largest speaker gaps: the-ai-conference 177 of 192, ai-devcon-tessl 162 of 207, qcon-infoq 126 of 152, black-hat 107 of 118, kubecon 95 of 152, ai-engineer 90 of 915, pydata 90 of 251, ai-council 88 of 94, ray-summit 85 of 103. `members-only` counts only a miss whose detail says the video requires channel membership; an age-restricted 403 stays a `miss`. A transcript is counted by its file, as `sync_catalog.py` counts it, so the table sees 4,056 where `query.py --stats` reports 4,052 for 2026 (the index leaves out the four files under the quality floor noted in the Transcripts row). After the free-route `--retry-misses` of 2026-12-09 (plan S6): of **4,132 talks from 2026**, **70 have no transcript**: 52 misses, every one with YouTube captions turned off by the uploader (the-ai-conference 43, code-with-claude 5, amld, databricks-dais, kubecon and rsac one each), 18 members-only (goto), 0 pending. Six misses had captions by then, and the QCon AI miss `0kZC1o4ttAQ` turned out to be an InfoQ presentation under a new title (now one talk, year 2025, with InfoQ's transcript). No official site but InfoQ publishes a transcript an anonymous client may fetch (`ai-conferences.md`, per conference). After the paid `supadata-generate` run of 2026-12-10 (plan S8, D4 option B): the maintainer chose 11 of the 52 caption-disabled misses (code-with-claude 5, the-ai-conference's six named keynotes), all 11 transcribed with exact timings for **622 credits**, 0 generate failures; the 2026 gap is now **59**: 41 misses left unbought on purpose (the-ai-conference 37, amld, databricks-dais, kubecon and rsac one each, every one "Subtitles are disabled for this video"), 18 members-only (goto), 0 pending. After the plan was merged with `main` the same day (PR #30: fully-connected-wandb now read from CoreWeave's channel): **4,137 talks from 2026**, **64 without a transcript** = the same 41 + 18, plus **5 pending** (new fully-connected-wandb uploads, fetched by the next refresh), and 1,180 without speakers. On 2026-12-31 the 41 misses left unbought were closed (2 had captions by then, 39 transcribed with `supadata-generate`, 0 failures) and 124 new uploads fetched: the only 2026 talks without a transcript file are the 18 members-only goto ones; 10 more (mlops-world-tmls 6, ndc 4) have near-empty captions under the quality floor. Re-measure with `cd tools && python3 refresh_report.py`. |
| Speakers from agendas (`agenda.py`) | Started 2026-11-10 with The AI Conference. `agenda.py` reads a conference's own agenda, matches sessions to the corpus's 2026 talks by exact normalised title and writes the stated speakers into a seed; anything ambiguous or merely close stays in an unmatched report. **82 of the 134 sessions** of the 2026 edition matched (52 did not: 5 without speakers, 1 ambiguous, 46 whose title the channel shortened or has not uploaded) and all 82 are seeded — one match was first withheld because the agenda's names would replace a speaker the talk already had (the mis-guessed "Startup Showdown"); the maintainer decided for the agenda's eleven names, and the guess is now blocked in `NOT_A_NAME`. That took the conference's speaker gap from **177 to 104 of 192** and the 2026 total from **1,580 to 1,507**. Of its 110 talks still without a session, 75 were uploaded before 30 September 2026: the 2025 edition's recordings, which the 2026 agenda cannot name. The other gap-list conferences have one "Agenda (2026)" research line each in `ai-conferences.md` (platform, endpoint, robots and terms); five sources are marked restricted there. No agenda was fetched from blackhat.com, claude.com/code-with-claude or wearedevelopers.com. Four tessl.io pages were read before its terms were read (they forbid automated access; the site is not fetched again, and its agenda comes from the Sessionize API, which is allowed); nothing from those pages is stored except the two public Sessionize URLs in `ai-conferences.md`. The record is in row S2 of `plans/coverage-speakers-transcripts.progress.md`. A rerun of `agenda.py` adds or replaces seed entries and never drops one, so a seeded talk cannot fall out of the catalogue when the agenda changes. qcon-infoq's 126 are podcasts, interviews and retitled uploads with no InfoQ page, not a matcher bug. On 2026-12-09 (plan S3) two more seeds: **ai-council** 82 of 86 sessions matched, 76 seeded (6 withheld: the talk carries its company, guessed as a speaker), speaker gap **88 → 12 of 94**; **ray-summit** (only two partial agendas, 24 sessions) 14 matched, 11 seeded (3 withheld, same reason), gap **85 → 74 of 103**. 2026 total **1,507 → 1,420**. **ai-devcon-tessl** (both 2026 Sessionize events): 46 of 116 sessions matched exactly at first, below the plan's half-way bar; on the maintainer's answer the matcher also reads a "Speaker: Title" byline and titles YouTube cut at 100 characters (a cut edition suffix; a cut title matching the start of its own speaker's agenda title, the one exception to exact titles), and seeds below half: 59 matched, 54 seeded (5 withheld, a title fragment guessed as a speaker), gap **162 → 138 of 207**. 2026 total **1,420 → 1,396**. Plan S4 (2026-12-09) added a Sched adapter for **kubecon**, **lf-ai-dev** and **mcp-dev-summit**: their channels cut most titles with "..." before the speakers, and on the maintainer's answer such a head may match the start of its session's agenda title when every name after "..." is one of that session's speakers (the second exception to exact titles). kubecon 123 of 606 sessions matched, 120 seeded, gap **95 → 15 of 152**; lf-ai-dev 65 of 278, 64 seeded, **27 → 4 of 70**; mcp-dev-summit 66 of 145, 61 seeded, **28 → 17 of 85** (9 withheld in all, `would-remove-speakers`). 2026 total **1,396 → 1,282**. Black Hat has no adapter (its site is restricted). Plan S5 (2026-12-09) added three adapters, all exact title: **mlops-world-tmls** (the TMLS speaker cards) 50 of 73 sessions matched and seeded, gap **58 → 8 of 60**, 2026 total **1,282 → 1,232**. **pydata** (pretalx, four 2026 events) 132 of 295 sessions matched, 129 seeded (3 withheld, `would-remove-speakers`), gap **90 → 48 of 251**; **ai-engineer** (`sessions.json` of three 2026 events, companies from `speakers.json`) 272 of 865 matched, 263 seeded (9 withheld, same reason), gap **90 → 76 of 915**. Both stay below half of their agenda sessions (the corpus holds only part of these agendas); on the maintainer's answer they are seeded anyway, by exact title and with no new rule. 2026 total **1,232 → 1,176**. code-with-claude, ai-dev-deeplearning, wearedevelopers, owasp-genai, sans-ai-summit and langchain-interrupt have a written reason in `ai-conferences.md`; devoxx and berkeley-agentic-ai-summit are left for row S5b of the plan. |
| Fetcher tests (`tools/test_fetch_transcripts.py`) | Done. **416 offline checks** over the pool, the routes, the year selection, the four failure classes, the off-IP lease rule, the caption-language selection and the opt-in `supadata-generate` route (never under `auto`/`exact`, `--limit`, known misses only, `--video`, segments in time order, the credit ledger). |
| Supadata credits | **622 in December 2026** (measured 2026-12-10, `~/.config/ai-talks-universe/credits-2026-12.log`): the eleven paid `supadata-generate` transcriptions of plan S8, in three runs of 176, 120 and 326; November closed at 231. On 2026-12-31 the ledger gained 126 (captions) and 1,876 (39 more `supadata-generate` talks at list price), 2,826 for the month. Breakdown and caveats in the credits bullet of *Handoff — running a transcript extraction* below. |
| Shared agent skill | Done — `ai-conference-talks`, in `.claude/skills/`, linked from `.agents/skills/` for shared discovery. Supports Claude Code, Copilot, Codex, OpenCode and Gemini CLI; setup and fallback in `GUIDE.md` §"With an AI agent". Rewritten 2026-09-01 around a retrieval ladder that costs ~17k tokens a question instead of ~150k — see *Making the skill affordable* in `HISTORY.md`. Revised 2026-09-02 (section F): no hard-coded counts, search the topic's words not the question, `~` timestamps cited as approximate, `-n` is a budget. Revised again for *Search enrichment*: `--facets` before choosing a slice, `--per-conference` instead of a five-call loop, `--excerpt`, the `--quotes`/`--outline` costs, synonyms-not-inflections in OR chains, `python3 tools/query.py` from the repo root, the semantic layer's caveats. |
| Transcripts | **4,310 of 10,731** on 2026-12-10, after the merge with PR #30 (`query.py --stats`): **4,079 exact**, 231 estimated; 2026: 4,069 of 4,137. Eleven of them are `source: "supa-gen"` (paid audio transcription, plan S8; see *Paid transcription of eleven caption-less talks* in `HISTORY.md`). The figures that follow are from 2026-10-19: **4,042 of 10,473** over 35 conferences: **3,811 exact**, 231 estimated. Four additional transcript files remain held back by the existing 10 words/minute quality floor. The 2026-10-19 refresh took two fetches: the first, capped at 300 credits, fetched 292 and recorded seven misses; the second, uncapped, took the remaining 167 — 139 fetched, 28 misses, every one a talk of The AI Conference with no captions on YouTube at all. Largest transcript collections: ai-engineer 809, wearedevelopers 441, qcon-infoq 351, pydata 248, microsoft-build 187, ndc 184, berkeley-agentic-ai-summit 159, devoxx 159, ai-devcon-tessl 156, kubecon 151, the-ai-conference 149. **The 2026 scope is complete**: 3,881 talks, 3,801 indexed transcripts (3,805 files), 76 recorded misses, zero pending. See *The refresh of 2026-10-19* in `HISTORY.md`. |
| Imports (`import_kb.py`) | Done for WeAreDevelopers World Congress 2026: 358 talks and their transcripts, from the private agenda-API corpus (`--kb`). Offline and rerunnable. |
| Workflows | `tests.yml` (lint + offline suites, 2026-09-11) and `pages.yml`. `kb-refresh.yml` was removed 2026-09-11 in favour of `tools/refresh_local.sh`, daily on this machine via systemd, because CI had no keys. `pages.yml` was rewritten on 2026-09-02: it now runs `tools/assemble_site.sh` and pushes only what the browser fetches to `gh-pages` as one orphan commit — 249 MB instead of the whole 411 MB repo. **Verified live 2026-09-02**: the merge of `infoq-presentations` was its first deploy — the assemble step reported 250 MB (transcripts 199 MB, tindex 46 MB, search-meta.json 5.7 MB), `gh-pages` is one orphan commit, and the `load` and `moments` suites pass 34 of 34 against the published site. `kb-refresh.yml` pushes a review branch instead of committing to `main`, after the run that did — see *The CI refresh regression* in `HISTORY.md`. |
| Published site | **Live** at <https://ppruchnerovic.github.io/ai-talks-universe/>, served from `gh-pages` — since 2026-09-02 the assembled 250 MB site rather than a mirror of the repository. |

## Verifying a change

```bash
python3 tools/verify.py                  # lint, registry, spec map, every test_*.py, numbers, rebuild
cd tools/uitest && node run.js           # nine suites, 229 checks, about four minutes
KB_URL=https://ppruchnerovic.github.io/ai-talks-universe/ node run.js load moments   # against production
```

The first `query.py` call after a corpus change rebuilds `talks.db` (48 s)
because `atu.db_stale()` sees `talks.json` or `data/transcripts/` newer than
the database — that is the mechanism working, not a fault. Read the browser
suite's **skip count** as well as its failures: a check whose fixture the
corpus does not have yet skips rather than fails, so a green run on a thin
corpus is weaker evidence than one on a full one. The last full run skipped
nothing.

Things a session has actually got wrong, kept here because each looked like
something else at the time:

* **Verify with**: `python3 tools/verify.py`, then `cd tools/uitest && node run.js` (all nine suites, about four minutes). The first `query.py` call rebuilds `talks.db` (48 s) if `data/transcripts/` or `talks.json` is newer than the DB on disk — `atu.db_stale()` working, not a fault.
* **The speaker rules are exact on their line arithmetic.** `DESC_SPEAKER_RE` must use `[ \t]*` after the colon, not `\s*` — `\s*` eats the newline and hands "* Joshua Corbett" to the name test, which rejects the bullet — and the line after the heading is counted from `m.end()`, not `m.start()`, because the pattern's leading `^\s*` matches the blank lines above the heading. Both mistakes were made and each looked like "the heading is never found".
* **`build_index.py` must iterate the shard terms sorted.** A set's order differs run to run, and the build's byte-identity — which the README promises and the review verified — quietly went with it until two consecutive builds were diffed.
* **The stemmer is memoised** (`functools.lru_cache`): un-memoised it took the build from 48 s to 1 m 54 s on ~30 million transcript tokens.
* **Relaxation order matters in both rankers**: "drop the commonest word" on `kubernetes zzzz` dropped *kubernetes*, since the typo is present in zero talks and so is never the commonest. A word present nowhere goes first.

* **Count transcripts by exact video id, never by filename prefix.** 48 ids
  begin with an underscore and `_misses.json` lives beside them, so a prefix
  filter under-reports by 48. This has caught two separate sessions.
* **`_misses.json`'s `reason` is the exception class, not the reason.** It is
  `"LookupError"` on every entry; the fact is in `detail`. The check in the
  handoff below reads `detail`.
* **`SUPADATA_API_KEY` and `YOUTUBE_API_KEY` live in `~/.bash_profile`**,
  which a non-login shell does not read. A tool-driven shell sees neither and
  the run silently degrades to the free routes. `source` it explicitly.
  `refresh_local.sh` and its timer read `~/.config/ai-talks-universe/env`
  instead.

## Handoff — running a transcript extraction

**Nothing is pending.** The 2026-10-19 refresh selected 466 talks of 2026;
a 300-credit fetch and a second, uncapped one took all of them — 431 arrived,
35 are facts about the video (*The refresh of 2026-10-19* in `HISTORY.md`).
The 422 talks the seven new conferences brought in were
fetched on 2026-09-01 (*Closing the 422* in `HISTORY.md`), the one the year-fallback fix
later moved into the scope went the same way (*The pre-2023 cut* in `HISTORY.md`), and
the 241 the 2026-09-06 refresh selected were fetched that day — 232 arrived, 9 are
facts about the video (*The refresh of 2026-09-06* in `HISTORY.md`). The
commands below are exactly what that run used, and the same shape as any future selection:

```bash
cd ~/git/ai-talks-universe/tools
source ~/.bash_profile                     # see below — this is not optional
.venv/bin/python fetch_transcripts.py --probe
.venv/bin/python fetch_transcripts.py --source supadata --min-year 2026 --workers 32 \
  && .venv/bin/python sync_catalog.py \
  && .venv/bin/python build_index.py
```

`--min-year 2026` re-derives its work from disk every time, so it selects
exactly what has no transcript yet — there is no list to keep and a rerun after
an interruption is safe. The ten `hi` talks were refetched on 2026-09-01 and
came back `hi` again; do not delete and refetch them a third time, and see *Bug
7 cannot be fixed by refetching* before deciding they look like a backlog. As of
that date the probe reports **both free exact routes usable** — the residential
IP has recovered — so `--source exact` is worth a look first if you would rather
spend a sitting than credits; it yields ~25 talks before the IP closes, against
~250 a minute on Supadata.

After any run, **check the languages of what arrived**, since `--source exact`
is the free-route path and route 2's `--sub-langs` hole is still open:

```bash
python3 - <<'EOF'
import json, glob, os
for f in glob.glob('data/transcripts/*.json'):
    if f.endswith('_misses.json'): continue
    L = (json.load(open(f)).get('language') or '')
    if not L.lower().startswith('en'): print(os.path.basename(f)[:-5], L)
EOF
```

A line here is not automatically a problem — the corpus holds Japanese, Spanish
and German talks that really are in those languages. What it catches is the
other kind: an English talk whose only caption track is somebody else's ASR.

- **Name `--source supadata` and raise `--workers` whenever `--probe` says the
  IP is spent.** That is the difference between ~3 talks a minute and ~250 —
  see *The 2026 extraction* in `HISTORY.md`. `--source exact` is right only when the free
  routes might actually work, because it pays two refusals a talk when they do
  not, and it holds the egress lease while doing so.
- **`--probe` first, every time.** It costs one credit and decides which of the
  two flags above you want.
- **Deps live in a venv at `tools/.venv`**, not in the system interpreter, so
  use `tools/.venv/bin/python`. `.gitignore` already covers `tools/.venv/`.
- **`SUPADATA_API_KEY` and `YOUTUBE_API_KEY` are exported in `~/.bash_profile`,
  which a non-login shell does not read.** A tool-driven or CI shell sees
  neither and the run silently degrades to the free routes. Source it
  explicitly. This cost real debugging time. (`refresh_local.sh` and its
  timer read them, with `GH_TOKEN`, from `~/.config/ai-talks-universe/env`.)
- **`sync_catalog.py` then `build_index.py` afterwards**, in that order:
  the first inlines the new transcripts into the markdown, the second rebuilds
  `talks.db` and the browser index. Neither touches the network.
- **Do not skip the rebuild.** The priority-1 run finished 39 minutes after the
  last `build_index.py`, so 276 fetched transcripts sat on disk invisible to the
  browser, the CLI and the markdown until the pair was re-run. A transcript that
  is not indexed is a credit spent for nothing. At 250 a minute this is worse,
  not better: chain the two commands onto the fetch so the window cannot open.
- **Check `_misses.json` after a big run**, and read the details rather than
  the count. Every entry should be a fact about the video — no captions, or a
  403 for a members-only recording. Anything that looks like a network verdict
  is a bug in the classification, and it is permanent: `--retry-misses` is the
  only way back.
- **622 of December's credits are recorded** in
  `~/.config/ai-talks-universe/credits-2026-12.log` (2026-12-10: 176, 120 and
  326, the eleven paid `supadata-generate` transcriptions of plan S8, at 2
  credits a started minute; the ledger takes the larger of that runtime
  price and the supplier's `x-billable-requests`, so it never under-counts;
  the billing dashboard is authoritative). The daily refresh draws on the
  same month.
  November closed at 231.
- **466 of October's 3,000 credits are recorded as attempted** in
  `~/.config/ai-talks-universe/credits-2026-10.log`: 299 and 167 from the two
  fetches of 2026-10-19, leaving a ledger budget of 2,534. September closed
  at 210. The ledger counts fetched and missed talks, plus
  talks left on a transient error since December; the
  billing dashboard is authoritative for actual charges and any extra
  language requests.

After the fetch and the rebuild, before committing — each of these is a bug
this repo has actually had:

```bash
python3 - <<'PY'                         # every miss must be about the video:
import json                              # no captions, or a members-only 403.
d = json.load(open('../data/transcripts/_misses.json'))
for v in d.values(): print(v.get('detail'))   # NOT 'reason' — see above
PY

cd uitest && node run.js && cd ..        # 229 checks; read the skip count too
```

`build_index.py` prints where `search-meta.json` stands against its 6 MiB
trigger; transcripts do not go into that file, so a transcript run should not
move it. Then commit `data/`, `talks/` and the refreshed numbers in `README.md`
and this file — see *Numbers to refresh when the corpus changes*.

Two things not to redo while in there: the twelve `hi` talks were refetched on
2026-09-01 and came back `hi` again, so do not delete and refetch them a third
time (*Bug 7 cannot be fixed by refetching* in `HISTORY.md`), and spending the
credit remainder on pre-2026 talks is a change of policy rather than a backlog
(*Collection is scoped to 2026* in `ARCHITECTURE.md`).

### Adding a conference

```bash
cd tools
# edit conferences.json and ai-conferences.md together
python3 check_registry.py
python3 sync_catalog.py --refresh -c <slug>                # enumerate first: enrich.py reads the catalog this writes
python3 enrich.py --all -c <slug> --include-unknown-year   # for scope "ai": the filter reads descriptions, so titles that never say "AI" are dropped until this runs
python3 sync_catalog.py                                    # derive again, now with the descriptions
python3 build_index.py
python3 fetch_transcripts.py --probe && python3 fetch_transcripts.py --source supadata -c <slug> --min-year 2026 --workers 32 \
  && python3 sync_catalog.py && python3 build_index.py
```

The fetch reports how many it **selected** before spending anything. If that
number is not the count of new 2026 talks without transcripts, the selection is
not what you think it is — stop and look before it costs credits. Prefer
per-edition playlists to a whole channel for vendors who publish far more than
their conference; if the recordings are unlisted, register a seed. Both are in
the README under *Adding a conference*, and the reasoning behind the last seven
additions is *The seven conferences added on 2026-09-01* in `HISTORY.md`.

## The quota — read this before a transcript run

Carried over from the WeAreDevelopers corpus, where it cost a day to establish,
and confirmed again here (blocked at 52 on a residential connection, 37 the
next day).

| Egress | Fetched before the block |
|---|---|
| Corporate NAT (Zscaler) | 235, then 52 in a later sitting |
| Residential ISP | 25, and 52 then 37 here |
| Mobile carrier | 22 |

**Read the Zscaler row with suspicion.** On 2026-09-01 a probe down that egress
reported `BLOCKED — spent`, and it was not the allowance: with Zscaler stopped,
the same probe on the same video minutes later returned 15,871 words. The
fetcher cannot tell a proxy interception from a YouTube block, so an unknown
share of what that row records may be the proxy rather than the quota — see
*Closing the 422* in `HISTORY.md`.

**yt-dlp metadata extraction draws on the same allowance.** This was suspected
and is now measured: with captions already exhausted at 52, `enrich.py`'s
yt-dlp route managed 369 videos before being refused outright. So the two stages
compete, and a metadata crawl costs you a transcript sitting. Do not run them
together, and prefer the Data API for metadata — a different service with its
own published quota, which does not touch this at all.

Slowing down does not help. What is metered is an allowance per egress IP that
refills over hours, and both free exact routes draw on the same one — yt-dlp is
a fallback for a *refusal*, not for an exhausted quota. Corporate NAT addresses
front many users and carry a larger allowance. Recovery is slow and uneven.

So the only two levers are more IPs, or a route that does not use ours, and
`fetch_transcripts.py` now implements both. `--proxy` / `--proxy-file` builds a
pool in which each proxy is an `Egress` with its own strikes, fetch count and
bench deadline; a block benches that one identity for `--proxy-cooldown`
minutes and the round carries on down the rest, so N usable residential IPs is
worth about N sittings. `SUPADATA_API_KEY` adds a fourth route with *exact*
timings fetched from their IPs, which the quota therefore does not touch — the
first route here that is both exact and unmetered, and the only one that would
work from CI.

**Supadata is the lever that was taken, and it is live.** `SUPADATA_API_KEY`
(Pro, 3,000 credits a month) and `YOUTUBE_API_KEY` are both exported in
`~/.bash_profile`; no proxy pool was bought. The trial settled the question with
numbers: 95 of 95, no misses, 0% charged for a captionless video against ~4.4%
on the free routes, so credits ≈ talks and a budget needs no headroom. Against
that, the free routes yield ~35 a sitting from this IP and the two of them draw
the *same* per-IP allowance, so they do not compose — clearing 2,000 talks that
way is two months of once-daily runs for about three hours of actual fetching.
What is being bought is the calendar, not the throughput.

Three properties in there are load-bearing and are covered by the offline
checks written alongside them (fake egresses and a faked HTTP layer, so they
need no network):

- **A block is retried on another identity, not deferred to the next round.**
  Otherwise every identity, as it hit its limit, would cost a talk it never
  actually refused. The retry budget is one attempt per identity plus one for
  the off-IP routes, capped at 8.
- **A block never becomes an estimate.** Under `--source exact`, a spent pool
  falls through to Supadata and then stops; it does not quietly return kome's
  interpolated timings. An unfetched talk is recoverable, a mislabelled
  transcript is not.
- **Supadata's 206 is a miss, its 402/429 is not.** "No captions for this
  video" is a fact about the video and gets written to `_misses.json`; "your
  account is out of credits" retires the route for the run and leaves the talk
  retryable. Account-level limits are also why 429 there is *not* treated as an
  IP block: benching an identity would not help. This property was documented
  before it was true — see *The 402 that was recorded as "no captions"* in `HISTORY.md`.

Hence `--retry-after MINUTES`, which parks the run and resumes; each round
re-derives its work from disk, so a blocked round costs only time. A block is
**not** written to `_misses.json` — that file means "this video has no
captions". Keeping the two apart is what lets a plain rerun collect everything a
block skipped.

Do not reach for the YouTube Data API for captions: `captions.download` requires
OAuth *and* permission to edit the video, so third-party talks return 403.
(The Data API *is* the right tool for descriptions — that is `enrich.py`.)

## Numbers to refresh when the corpus changes

`query.py --stats` prints the talk, transcript, conference and year counts
from the index, per year and per conference — start there. `README.md` states
12,653 talks / 4,670 transcripts / 58 conferences / 22,623 enumerated, and how
many of them are 2026 and how many of those are transcribed; this file states
transcript, description, year, tag and speaker coverage, the per-conference
transcript split, the 2026 pending backlog, the passage count, the credits
spent this month, and the sizes of `talks.db`, `search-meta.json` and
`tindex/`. `sync_catalog.py` prints the coverage at the
end of a run and `build_index.py` prints the passage count, the sizes and where
`search-meta.json` stands against its 6 MiB trigger.

Count transcripts by **exact video id**, never by filename prefix: 48 ids begin
with an underscore and `_misses.json` lives beside them, so a prefix filter
under-reports by 48. This has now caught two separate sessions.
