# Progress: retire specs/

Goal file: `plans/retire-specs.goal.md`. One row per unit; the loop
(`atu-bd-loop`, `EPIC=atu-wsq`) reads the Status cell. Status is `todo`,
`done` or `blocked: <reason>`.

| Unit | Bead | Scope | Status | Est | Peak | Commit | Gate tree | Proof | Review | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| S21 | atu-wsq.1 | fix wrong statements: secrets, commit style, weekly bot | done | 15k | ~45k | e4eef79a1 | 4cf1fb385205 | GATE PASS unit=S21 (base f1da492fe; fast check_specs, FULL green); FULL baseline on the untouched tree passed, .lh/baseline.txt empty | milestone only | Secrets fixed in specs/README.md, CONTRIBUTING.md, docs/STATE.md (2 places); publishing.md Local setup was already right. No third location: Python tools read only the environment, refresh_local.sh sources the env file ($ATU_ENV_FILE only overrides its path). Commit style: Conventional Commits in CONTRIBUTING.md and publishing.md Git conventions; no repo hook (core.hooksPath is user-level). publishing.md opening now describes the daily local refresh PR. No derived data changed, no UI suite needed. |
| S22 | atu-wsq.2 | refresh_local.sh: suites, gh host, chore(refresh) | done | 10k | ~40k | fb31f9f2f | f56c3a77dff7 | GATE PASS unit=S22 (base 32eed397d; fast bash -n + test_refresh_report, FULL green); `bash -n tools/refresh_local.sh` ok; `tools/refresh_local.sh --dry-run` rc 0, passed the scoped gh check and printed `git commit ... chore(refresh): refresh the catalogue 2026-12-10` | none (not required) | Suite loop now = tests.yml's ten (test_agenda added). `gh auth status --hostname github.com`. Commit and PR title `chore(refresh): refresh the catalogue <date>`. Only other match on the old title: docs/GUIDE.md (described the removed weekly workflow; rewritten); refresh_report.py and tools/systemd/ never matched on it. specs/publishing.md updated (ten suites, gh host, title, diagram). No derived data changed, no UI suite needed. |
| S23 | atu-wsq.3 | short AGENTS.md, delete CLAUDE.md | done | 15k | ~45k | aba2bbc96 | fc68d4558b9b | GATE PASS unit=S23 (base fab316b97; fast: no CLAUDE.md, AGENTS.md 40 lines, check_specs; FULL green); `claude -p "Quote line 1 of your project instructions verbatim; do not read any file"` in the repo returned `# For AI agents working on this repository` = AGENTS.md line 1 | none (not required) | AGENTS.md (40 lines): skill pointer first, routing table from specs/README.md (plus a refresh row spanning catalog-sync, transcripts, publishing), rules: derive+index twice and diff, counts only from query.py --stats, exact never-commit list vs committed generated talks.json/csv, talks/, search-meta, tindex/, no cloud transcript fetching, both key locations (S21), tools/.venv/bin/python. CLAUDE.md deleted; only other reference was specs/publishing.md (open-source set), fixed. specs/README.md: routing section dropped, cross-cutting rules cut to registry pairing, spec size, check_specs (AGENTS.md carries the rest); file table untouched. Registry-pairing rule stays in specs/README.md (not in the bullet list). No derived data changed, no UI suite needed. |
| S24 | atu-wsq.5 | build_index.py --no-sqlite (red first) | todo | 20k | | | | | | |
| S25 | atu-wsq.6 | tools/verify.py in CI and refresh | todo | 40k | | | | | | |
| S26 | atu-wsq.7 | fetcher guards (red first) | todo | 40k | | | | | | |
| S27 | atu-wsq.8 | tools/test_contracts.py | todo | 35k | | | | | | |
| M21 | atu-wsq.22 | review S21-S27 | todo | 60k | | | | | | |
| S28 | atu-wsq.10 | uniform headers + check_docs.py | todo | 45k | | | | | | |
| S29 | atu-wsq.11 | docs/DECISIONS.md, recipes to CONTRIBUTING | todo | 30k | | | | | | |
| S30 | atu-wsq.12 | retire data-model.md | todo | 35k | | | | | | |
| S31 | atu-wsq.13 | retire catalog-sync.md | todo | 45k | | | | | | |
| S32 | atu-wsq.14 | retire transcripts.md + transcripts-generate.md | todo | 45k | | | | | | |
| S33 | atu-wsq.15 | retire search-cli.md + skill.md | todo | 35k | | | | | | |
| S34 | atu-wsq.16 | retire search-browser.md | todo | 30k | | | | | | |
| S35 | atu-wsq.17 | retire semantic.md | todo | 25k | | | | | | |
| S36 | atu-wsq.18 | retire publishing.md | todo | 35k | | | | | | |
| S37 | atu-wsq.9 | index.html filter table | todo | 40k | | | | | | |
| S38 | atu-wsq.4 | search-meta.json under 6 MiB | todo | 40k | | | | | | |
| S39 | atu-wsq.19 | delete specs/README + ARCHITECTURE, check_docs only, final AGENTS.md | todo | 30k | | | | | | |
| M22 | atu-wsq.23 | the whole plan vs Done when | todo | 60k | | | | | | |

## Lessons

(Add a line when a unit learns something the next one needs. Keep it short, and
remove lessons that a check now enforces.)
