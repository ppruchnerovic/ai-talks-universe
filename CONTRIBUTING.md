# Contributing

Thanks for looking. The most useful contribution is a conference the corpus
does not have yet; the recipe is below and needs no credentials. Bug fixes,
search improvements and doc corrections are welcome too. Everything here is
distilled from [`specs/publishing.md`](specs/publishing.md), which stays the
source of truth if the two ever disagree.

## Ground rules

- Open an issue before a large change so the approach can be agreed first.
  Small fixes can go straight to a pull request.
- Never commit secrets. API keys are read from environment variables and the
  tools degrade to free routes without them. The maintainer exports them in
  `~/.bash_profile` for interactive shells (a non-login shell must `source`
  it); `tools/refresh_local.sh` and its timer read
  `~/.config/ai-talks-universe/env` (mode 600) instead.
- Never commit derived artefacts: `data/talks.db`, `_site/`,
  `data/embeddings/`, any virtualenv. `.gitignore` covers them; check
  `git status --porcelain` after a rebuild.
- Do not fetch transcripts from CI or a cloud machine. YouTube meters the
  caption endpoint per IP and blocks cloud ranges. The maintainer's daily
  `tools/refresh_local.sh` does it; contributors need not.
- Be kind. The [code of conduct](CODE_OF_CONDUCT.md) applies everywhere in
  this project.

## Local setup

Python 3.12 (CI pins it) and, for enumeration, `yt-dlp` on `PATH`. The
search CLI and the offline test suites need nothing else.

```bash
python3 -m venv tools/.venv && source tools/.venv/bin/activate
pip install -r tools/requirements.txt        # fetcher deps; yt-dlp also enumerates
cd tools/uitest && npm install && cd -       # Playwright + Chromium, only for the browser tests
tools/install_semantic.sh                    # optional embedding layer, see specs/semantic.md
```

Optional keys, both free tiers: `YOUTUBE_API_KEY` for descriptions and dates
(`docs/GUIDE.md` has the console recipe), `SUPADATA_API_KEY` for transcripts
from any network. The Python tools read only the environment, so export them
in your shell; `tools/refresh_local.sh` and its timer read
`~/.config/ai-talks-universe/env` instead (see Ground rules).

## Adding a conference

1. Add a block to `ai-conferences.md` saying what the conference is, where its
   recordings live and why it belongs, and a matching entry to
   `conferences.json`. The `fields` object at the top of the JSON documents
   the non-obvious keys; copy a neighbouring entry for the shape.
2. Prefer per-edition playlists over a whole channel when the channel
   publishes far more than the conference. Use `"scope": "ai"` for a general
   conference with AI tracks, `"scope": "all"` for a dedicated one.
3. Run it:

   ```bash
   cd tools
   python3 check_registry.py                   # the two files must agree
   python3 sync_catalog.py --refresh -c <slug> # enumerate just this one
   python3 build_index.py
   python3 query.py --conference <slug> -n 5   # does it look right?
   ```

4. Commit `conferences.json`, `ai-conferences.md`, the new `data/catalog/`
   file, and the regenerated `data/talks.*`, `talks/`, `data/search-meta.json`
   and `data/tindex/`. Do not fetch transcripts in the same pull request.

If the recordings are unlisted on YouTube, enumeration cannot see them; read
"Adding a conference" in `docs/GUIDE.md` for the seed-file route.

## Verifying a change

1. Commit, then run `python3 tools/verify.py` (it needs `ruff`: `pip install
   ruff`). In this order, stopping at the
   first failure: `ruff check .`, `check_registry.py`, `check_specs.py`, every
   `tools/test_*.py` (found by glob, so a new suite needs no list), a
   `talks.db` determinism check on a small fixture, `refresh_docs.py
   --check`, and, on a clean tree only, `sync_catalog.py` and
   `build_index.py` once each, after which `git status --porcelain` must be
   empty: that catches a hand edit to `data/talks.json` or `talks/` and a
   build that is not byte-identical run to run. Each failure prints the rule
   it enforces and why. CI runs `verify.py --ci`, which never builds
   `talks.db`. The first `query.py` call after a corpus change rebuilds
   `talks.db` (about 48 s, said on stderr): that is `atu.db_stale()` working,
   not a fault.
2. If you touched `index.html`, `build_index.py` or the site assembly:
   `cd tools/uitest && node run.js`. About four minutes. Read the skip count
   as well as the failures: a check whose fixture the corpus lacks skips
   rather than fails. `ranking` skips its CLI half without `talks.db`.
3. If you changed what `index.html` fetches, change `tools/assemble_site.sh`
   in the same commit. Nothing else publishes it; the `navigation` suite runs
   it, so a path it forgets fails there.
4. After a deploy: `KB_URL=https://ppruchnerovic.github.io/ai-talks-universe/ node run.js load moments`
   in `tools/uitest`, and read the `du` lines in the `pages.yml` log, the only
   size report for the site (GitHub Pages' ceiling is 1 GB).

The pull request template's checklist still names the suites one by one; this
list is the current one (the template is outside this change).

## Docs and numbers

- Never quote corpus counts from memory. `python3 query.py --stats` computes
  them; `specs/publishing.md` lists which files carry which numbers.
- Specs in `specs/` are the source of truth for an agent working on the
  repo. If your change makes a spec wrong, fix the spec in the same pull
  request.
- Finished items in `docs/TODO.md` are deleted, and their write-up goes into
  `docs/HISTORY.md` under a dated section.
- User-visible changes get a line under *Unreleased* in `CHANGELOG.md`.

## Git conventions

- Conventional Commits: `<type>(<scope>): <summary>`, imperative, at most 72
  characters, no trailing period: *docs(plan): add the retire-specs plan*.
  The maintainer's agent hook checks this; the repository has no commit
  hook, so nothing enforces it for other contributors. Older history uses
  plain sentences without a type prefix.
- One branch per piece of work, merged with an explicit merge commit.
- Never base work on a `refresh-YYYY-MM-DD` branch (the daily refresh's
  pull request) or `gh-pages` (one orphan commit, rewritten on every deploy).
