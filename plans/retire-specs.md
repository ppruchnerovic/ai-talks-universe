# Brief: retire specs/, orient agents with checks, code guards and file headers

Epic `atu-wsq`. Goal file: `plans/retire-specs.goal.md`. Progress:
`plans/retire-specs.progress.md`.

## Why

An audit of 211 agent sessions (2026-12-10; the inputs are kept outside the repo
under `~/.local/share/atu-session-audit/2026-12-10/`) found these patterns:

- Agents read `AGENTS.md` and `specs/README.md`, then one to three specs.
- The specs made agents more correct: rules were followed, and review findings
  were grounded in spec text. They did not measurably save tokens.
- The cost was prose that drifts. 11 of 30 checked spec claims were stale (line
  numbers, counts, claims about other docs), and reviewers kept raising doc
  repair rows.
- The biggest reliability gains came from scripts and checks.

A four-round review with a second model concluded that the knowledge should
move into executable checks, guards in the code and the files' own header
comments. The folders are not to be restructured.

## Hard rules

- The flat `tools/` layout and the single-file, no-build-step `index.html` stay.
  Do not move modules into packages and do not split the page.
- Do not polish a spec that a later session dissolves. In specs, make only
  correctness fixes.
- A spec is deleted only when every rule in it has a named new home: a check in
  `tools/verify.py` or a test, a guard in code, the owning file's header,
  `docs/DECISIONS.md`, or `CONTRIBUTING.md`. The session's progress row lists
  each rule with its new home.
- `check_specs.py` (later `check_docs.py`) and `FULL` pass after every commit;
  the spec map is never left broken mid-migration.
- One short `AGENTS.md` is the only always-loaded agent file. There is no
  `CLAUDE.md` and no router hook (maintainer decision, atu-wsq.21). Claude Code
  loads `AGENTS.md` itself when no `CLAUDE.md` exists.
- No paid API calls and no transcript fetching. This plan changes code and docs,
  not the corpus, except for S38 (search-meta size), which rebuilds derived data
  offline.
- Never quote counts from memory: `python3 tools/query.py --stats`.
- No file:line citations and no hand-written corpus counts in any doc this plan
  writes.

## Done when

1. `specs/` no longer exists; `grep -rn 'specs/'` finds only history
   (`CHANGELOG.md`, `docs/HISTORY.md`, `plans/` records).
2. `tools/verify.py` runs in CI (`tests.yml`) and in `tools/refresh_local.sh`
   and passes on `main`. Hand-editing `talks.json`, or nondeterministic output,
   makes it fail with a message that names the rule.
3. `tools/check_docs.py` enforces the uniform header (Role, Inputs/Outputs,
   Invariants, Couplings, External facts) on every `tools/*.py`, `tools/*.sh`
   and on `index.html`.
4. `tools/test_contracts.py` covers what `SKILL.md` needs from the CLI, and the
   per-talk field parity talks.json ↔ search-meta ↔ index.html.
5. The fetcher refuses to run under CI, re-execs into `tools/.venv`, cannot write
   a network verdict into `_misses.json`, and runs or prints the follow-up
   derive.
6. `docs/DECISIONS.md` holds the cross-cutting rationale and `CONTRIBUTING.md`
   holds the multi-tool recipes.
7. `AGENTS.md` is at most about 40 lines, its coupling table names a contract
   test for each row, and `CLAUDE.md` is gone.
8. `data/search-meta.json` is under 6 MiB.
