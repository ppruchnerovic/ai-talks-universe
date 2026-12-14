# For AI agents working on this repository

**Querying the corpus?** Use `.claude/skills/ai-conference-talks/SKILL.md`
(`.agents/skills/ai-conference-talks` links to it) and stop here. The rest is
for changing the repo.

## Where to look

| Task | Read |
|---|---|
| A system boundary or a flow across domains | `specs/ARCHITECTURE.md`, then the linked owner |
| What counts as a talk, who spoke, what it is about | `specs/data-model.md`, then `specs/catalog-sync.md` for the rerun |
| Add or fix a conference | `specs/data-model.md` (registry) and `specs/catalog-sync.md` (recipe) |
| More transcripts, or a fetch is failing | `specs/transcripts.md` (quota first); paid audio: `specs/transcripts-generate.md` |
| Terminal search results or the skill | `specs/search-cli.md`; browser must match: `specs/search-browser.md` |
| The page, browser ranking or a UI test | `specs/search-browser.md` |
| A CLI flag or output field | `specs/search-cli.md`, then `specs/skill.md` |
| Embeddings or hybrid ranking | `specs/semantic.md` |
| CI, publishing, docs numbers, verifying a change | `specs/publishing.md` |
| The refresh (daily local or by hand) | spans `specs/catalog-sync.md`, `specs/transcripts.md` and `specs/publishing.md` |

`specs/README.md` maps every file to its spec.

## Rules

- Derive and index-build are offline and byte-identical: run `sync_catalog.py`
  (no `--refresh`) and `build_index.py` twice and diff (`git status` empty).
- Corpus counts come only from `python3 tools/query.py --stats`, never from
  memory or a doc.
- Never commit `data/talks.db`, `_site/`, `data/embeddings/`,
  `tools/.venv/`, `tools/.venv-semantic/`, `tools/uitest/node_modules/`,
  `tools/__pycache__/` or `logs/`. The generated `data/talks.json`,
  `data/talks.csv`, `talks/`, `data/search-meta.json` and `data/tindex/` are
  committed.
- Never fetch transcripts from a cloud machine.
- Secrets are environment variables: `~/.bash_profile` exports them for
  interactive shells (a non-login shell must `source` it); `refresh_local.sh`
  and its timer read `~/.config/ai-talks-universe/env` (mode 600). Never write
  a value into the repo.
- Run enumeration with `tools/.venv/bin/python`, not `python3`; the fetcher
  re-execs into it by itself.
