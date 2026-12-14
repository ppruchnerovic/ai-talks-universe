# Spec map

Which spec covers which files. [`AGENTS.md`](../AGENTS.md) is the entry
point and routes a task to a spec; read that one spec, then do the task. Specs
are the source of truth: trust them over re-reading the code, and if you
find a spec is wrong, fix the spec in the same change.

Specs define current behavior and rules for changing it. This map
provides brief orientation; [ARCHITECTURE.md](ARCHITECTURE.md)
maps system boundaries, artifact ownership and cross-domain contracts.
Domain specs own detailed behavior and their local diagrams. Docs explain
tradeoffs and rationale (`docs/ARCHITECTURE.md`), operation (`docs/GUIDE.md`),
current measurements (`docs/STATE.md`) and provenance (`docs/HISTORY.md`).
A doc's name, diagrams or use of present tense do not determine its role.
Specs never depend on explanatory docs having been read; cite doc sections,
not line numbers. If implementation and a spec disagree, fix the drift in
the same change.

## What the app is

A knowledge base of recorded AI conference talks. Collection tools retain
listings, metadata and transcripts in disk caches. Offline derivation turns
those caches into JSON, CSV and per-talk Markdown; an offline index build
serves the static browser and terminal readers. The shared agent skill uses
the terminal tools, with optional embeddings available to CLI search.

See [the system boundary diagram](ARCHITECTURE.md#system-boundaries) when
changing how those pieces connect. For a local change, go directly to the
domain below.

## Which spec covers what

| Spec | Read it when you touch | Files it maps |
|---|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | System boundaries, major flows, artifact ownership, cross-domain dependencies | `specs/`, `docs/ARCHITECTURE.md` |
| [data-model.md](data-model.md) | The record/derivation diagrams, registry schema, what a talk record contains, how speakers/topics/year/AI filter are derived, the four corpus representations, shared helpers | `conferences.json`, `ai-conferences.md`, `tools/atu.py`, `tools/check_registry.py`, `talks/`, `data/talks.{json,csv}`, `tools/test_speakers.py`, `tools/test_topics.py` |
| [catalog-sync.md](catalog-sync.md) | The pipeline-stage diagram, enumerating listings, enriching metadata, importing seeds or InfoQ, taking speakers from a conference agenda, deriving the corpus, adding a conference | `tools/sync_catalog.py`, `tools/enrich.py`, `tools/infoq.py`, `tools/import_kb.py`, `tools/agenda.py`, `data/catalog/`, `data/seeds/`, `data/infoq/`, `tools/test_infoq.py`, `tools/test_agenda.py`, `tools/fixtures/agenda/` |
| [transcripts.md](transcripts.md) | Fetcher diagrams, fetching captions, the route ladder, the four failure classes, the per-IP quota and egress pool, running an extraction | `tools/fetch_transcripts.py`, `data/transcripts/`, `logs/`, `tools/test_fetch_transcripts.py` |
| [transcripts-generate.md](transcripts-generate.md) | The opt-in paid `--source supadata-generate` route: Supadata's docs and price, by name only, known misses only, honest labels, never paid twice, the credit ledger | `tools/fetch_transcripts.py`, `tools/test_fetch_transcripts.py` |
| [search-cli.md](search-cli.md) | Ranking, index and excerpt diagrams, the query language, ranking, the SQLite schema and `DB_SCHEMA_VERSION`, excerpt budgets, CLI output formats | `tools/query.py`, `tools/excerpt.py`, `data/talks.db`, `tools/test_query.py`, `tools/test_stem.py`, `tools/test_excerpt.py` |
| [search-browser.md](search-browser.md) | The browser request diagram, static page, its ranking and facets, the shard and meta file formats, the index builder, the UI test suites | `index.html`, `tools/build_index.py`, `tools/assemble_site.sh`, `data/search-meta.json`, `data/tindex/`, `tools/test_build_index.py`, `tools/uitest/` |
| [semantic.md](semantic.md) | The semantic integration diagram, opt-in embedding layer, its install, how it fuses into `query.py`, graceful absence | `tools/semantic.py`, `tools/build_embeddings.py`, `tools/install_semantic.sh`, `tools/requirements-semantic.txt`, `tools/test_semantic.py`, `data/embeddings/` |
| [skill.md](skill.md) | The retrieval sequence and shared agent skill: its retrieval ladder, citation rules, and every CLI flag and output string it depends on | `.claude/skills/ai-conference-talks/SKILL.md`, `.agents/skills/ai-conference-talks`, `tools/test_contracts.py` |
| [publishing.md](publishing.md) | Publish/refresh diagrams, GitHub Pages publish, the daily local refresh, what is committed vs. ignored, local setup, the verification checklist, which doc holds which numbers, git conventions | `.github/workflows/*.yml`, `tools/verify.py`, `tools/check_specs.py`, `tools/refresh_local.sh`, `tools/refresh_docs.py`, `tools/systemd/`, `tools/install_refresh_timer.sh`, `.gitignore`, `tools/refresh_report.py`, `tools/test_refresh_report.py`, `tools/requirements.txt`, `README.md`, `docs/`, `CONTRIBUTING.md` |

## Cross-cutting rules

The repo-wide agent rules (offline byte-identical rebuilds, counts from
`query.py --stats`, what is never committed, secrets) live in
[`AGENTS.md`](../AGENTS.md). Spec-map rules:

* Edit `conferences.json` and `ai-conferences.md` together; `check_registry.py` verifies they agree.
* Keep each spec 50–500 lines. Split before it grows past that.
* `tools/check_specs.py` verifies that every file the table above maps exists and that every script in `tools/` is named by some spec. Run it after adding, moving or deleting a tool.
