# Goal file: retire specs/

Plan: `plans/retire-specs.md` (the brief: why, hard rules, "Done when").
Progress: `plans/retire-specs.progress.md`. Epic `atu-wsq`; each unit has a bead
whose `metadata.unit` names it. The loop runs them with
`EPIC=atu-wsq atu-bd-loop`; its gate lines live outside the repo, in
`~/.config/atu-bd-loop/retire-specs.sh`, so a session cannot widen them.
Plan base: `8e6773358` (main when the plan was written).
Milestones: after S27 (M21, end of leg 1), after S39 (M22, end of the plan).
Turn backstop: 60 per session, 40 per milestone.

## Decisions (defaults; change them in this file before the session that uses them)

- **D1 Branches:** leg 1 (S21-S27, M21) on `refactor/retire-specs-1` from `main`.
  Leg 2 (S28-S39, M22) on `refactor/retire-specs-2` from `main` after the
  maintainer merged leg 1 (`atu-bd-loop --base-here` after the merge). Sessions
  commit locally. Nobody pushes, opens or merges a PR; the milestone prints the
  push and `gh pr create` commands for the maintainer.
- **D2 Header format:**
  - Every `tools/*.py` module docstring, every `tools/*.sh` top comment block
    and an HTML comment at the top of `index.html` carry these five labelled
    parts, in this order: `Role:`, `Inputs/Outputs:`, `Invariants:`,
    `Couplings:`, `External facts:`.
  - A part may say `none`. Each header is at most about 60 lines.
  - Per-function behaviour belongs in function docstrings, not in the header.
  - Invariants state the rule and the reason in one or two lines.
- **D3 Where knowledge goes:**
  - An enforceable rule becomes a check in `tools/verify.py` or a test, or a
    guard in code, and its prose is deleted.
  - Local rationale and vendor or operational facts go into the owning file's
    header.
  - Cross-cutting rationale goes into `docs/DECISIONS.md`.
  - A recipe that spans several tools goes into `CONTRIBUTING.md`.
  - Nothing goes into a new prose file.
- **D4 No spend:** no Supadata, no YouTube API, no transcript fetching.
  Enumeration (`sync_catalog.py --refresh`) is not run either.
- **D5 CI cost:** CI never builds `talks.db`. `verify.py --ci` uses
  `build_index.py --no-sqlite`; `talks.db` determinism is tested on a small
  fixture.

## Shared definitions (every session uses these)

`GATE` = `~/.claude/skills/long-horizon/scripts/gate.sh`

`FULL` (run from the repo root):

```
cd tools && python3 check_registry.py && if [ -f check_docs.py ]; then python3 check_docs.py; else python3 check_specs.py; fi && for t in test_*.py; do python3 "$t" >/dev/null || { echo "FAIL $t"; exit 1; }; done && cd .. && ruff check .
```

`IDEM` (offline; a subshell, so it leaves the directory alone):

```
( cd tools && for i in 1 2; do python3 sync_catalog.py >/dev/null && python3 build_index.py >/dev/null || exit 1; done && test -z "$(git status --porcelain)" )
```

`VERIFY` (from S25 on) = `<IDEM> && python3 tools/verify.py`

Scopes (`P` = `plans/**`, `DOCS` = `specs/** docs/** CONTRIBUTING.md README.md CHANGELOG.md AGENTS.md`):
the exact `--scope` of each unit is in `~/.config/atu-bd-loop/retire-specs.sh`
(`unit_cfg`), and each session below names it. Gate command shape:

```
GATE --unit <U> --base <green base> [--red <red commit>] --scope "<scope>" [--tests "<tests>"] --fast "<fast>" --full "<FULL>" --baseline .lh/baseline.txt
```

`<green base>` = `git rev-parse --short refs/lh/retire-specs/green`, or the plan
base before the first green unit.

UI suite: `cd tools/uitest && node run.js` (about 4 minutes). Run it in every
session that changes `index.html` or derived data, and write its check and skip
counts into the row. It is not part of the gate.

## Rules for every session

- Start: `AGENTS.md` is loaded already. Read the brief's "Hard rules", this
  unit's section, and only the specs and files the bullets name.
- Commits: Conventional Commits `<type>(<scope>): <summary>`, ≤72 chars,
  imperative, no AI trailers. No push, no PR, no merge (D1). Add a
  `CHANGELOG.md` entry under *Unreleased*.
- A new `tools/test_*.py`:
  - Before S25: add it to the suite lists in `.github/workflows/tests.yml` and
    `tools/refresh_local.sh`.
  - From S25 on: `verify.py` runs every `tools/test_*.py` by glob, so there is
    nothing to add.
  - Either way, a new tool must satisfy `check_specs.py` or `check_docs.py`.
- If derived data changes: `IDEM`, then `python3 tools/refresh_docs.py`, then
  commit.
- Retiring a spec (S30-S36, S39):
  - In the row's Notes, list every rule of the spec with its new home (D3).
  - Delete the spec and its row in `specs/README.md` in the same commit, and
    fix every link to it (`grep -rn '<spec name>'`).
  - `check_specs.py` must pass.
- Counts come from `python3 tools/query.py --stats`, never from memory or a
  doc. Write no file:line citations.
- Around 150k context: finish the unit, fill in the row, commit; do not start
  the next unit.

---

## Session 21: fix the wrong statements   (est. 15k, bead atu-wsq.1)

/goal Session 21 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S21` line from the session's gate command run after that commit, row S21 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Work on `refactor/retire-specs-1` (D1); its first commit already holds the
  plan files. Run `FULL` once on the untouched tree and write any failing lines
  to `.lh/baseline.txt` (expected: empty).
- Secrets: `specs/README.md` says "shell profile" and `CONTRIBUTING.md` says
  nothing reads a file. The truth, from `specs/publishing.md` "Local setup":
  `~/.bash_profile` for interactive shells, and
  `~/.config/ai-talks-universe/env` for `refresh_local.sh` and the timer.
  Correct every file that states it (`grep -rn 'shell profile\|bash_profile'`).
- Commit style: `specs/publishing.md` "Git conventions" and `CONTRIBUTING.md`
  say "no type prefix". The repo uses Conventional Commits, checked by the
  maintainer's agent hook; there is no repo hook. Say so.
- `specs/publishing.md`'s opening still describes the removed weekly bot. Fix it.

Scope: `DOCS P`. Fast: `cd tools && python3 check_specs.py`. Red first: no.
Discussion: no. Review: milestone only.
Stop and ask if: a file gives a third secrets location that the code actually
reads.

## Session 22: refresh_local.sh fixes   (est. 10k, bead atu-wsq.2)

/goal Session 22 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S22` line from the session's gate command run after that commit, row S22 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- The suite loop in `tools/refresh_local.sh` runs 9 suites; `tests.yml` runs
  10. Add `test_agenda`.
- The gh authentication check has no host flag. Scope it to `github.com`.
  Session 81 broke when `GITHUB_TOKEN` and a keyring login coexisted.
- The commit message and the PR title are "Refresh the catalogue: <date>".
  Change both to `chore(refresh): refresh the catalogue <date>`. Grep for
  anything that matches on the old title (refresh_report, docs, the systemd
  unit) and update it.
- Proof: `bash -n tools/refresh_local.sh`, and `tools/refresh_local.sh
  --dry-run` (prints the plan, changes nothing).

Scope: `tools/refresh_local.sh tools/systemd/** tools/refresh_report.py tools/test_refresh_report.py DOCS P`.
Fast: `bash -n tools/refresh_local.sh && cd tools && python3 test_refresh_report.py`.
Red first: no. Discussion: no.

## Session 23: one short AGENTS.md, no CLAUDE.md   (est. 15k, bead atu-wsq.3)

/goal Session 23 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S23` line from the session's gate command run after that commit, row S23 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- `AGENTS.md`, at most about 40 lines, in this order:
  1. Querying the corpus? Use `.claude/skills/ai-conference-talks/SKILL.md`,
     and stop here.
  2. A task routing table, moved in from `specs/README.md`. It says that
     refresh work spans catalog-sync, transcripts and publishing.
  3. The rules:
     - run the derive and index twice and diff;
     - counts only from `query.py --stats`;
     - the exact never-commit list, as opposed to the committed generated
       `talks.json`, `talks/` and `tindex/`;
     - no transcript fetching from cloud machines;
     - both key locations (as fixed in S21);
     - `tools/.venv/bin/python` for the fetcher and enumeration.
- Delete `CLAUDE.md` (decision atu-wsq.21). Claude Code loads `AGENTS.md`
  when no `CLAUDE.md` exists. Remove every reference to `CLAUDE.md`
  (`grep -rn CLAUDE.md`, except CHANGELOG and HISTORY).
- `specs/README.md`: drop its routing section and the cross-cutting rules that
  `AGENTS.md` now carries. Keep the file table `check_specs.py` parses.
- Proof: in a fresh headless session in the repo, `claude -p "Quote line 1 of
  your project instructions verbatim; do not read any file"` returns
  `AGENTS.md` line 1.

Scope: `CLAUDE.md .claude/skills/** .agents/** .github/** DOCS P`.
Fast: `test ! -e CLAUDE.md && test "$(wc -l < AGENTS.md)" -le 45 && cd tools && python3 check_specs.py`.
Red first: no. Discussion: no.

## Session 24: build_index.py --no-sqlite   (est. 20k, bead atu-wsq.5)

/goal Session 24 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S24` line from the session's gate command run after that commit, row S24 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- `build_index.py --no-sqlite` writes `search-meta.json` and `tindex/` only
  (D5). A full build is unchanged.
- Red first: new `tools/test_build_index.py`. Build into a temp dir with and
  without the flag, from a small fixture or the real catalogue read-only. Show
  that no `talks.db` is written and that search-meta and tindex are
  byte-identical to the full build. `GATE --expect-red`; commit
  `test(index): ... (red)`.
- Add the suite to `tests.yml` and `refresh_local.sh` (Rules); describe the
  flag in `specs/search-browser.md`.

Scope: `tools/build_index.py tools/test_build_index.py tools/fixtures/** tools/refresh_local.sh .github/workflows/tests.yml DOCS P`.
Tests: `tools/test_build_index.py`. Fast: `cd tools && python3 test_build_index.py`. Red first: yes.

## Session 25: tools/verify.py   (est. 40k, bead atu-wsq.6)

/goal Session 25 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S25` line from the session's gate command run after that commit, row S25 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- `tools/verify.py` runs, in this order and stopping at the first failure:
  1. `ruff check .`
  2. `check_registry.py`
  3. `check_specs.py`, or `check_docs.py` once it exists
  4. every `tools/test_*.py`, found by glob
  5. `refresh_docs.py --check`
  6. on a clean tree only: `sync_catalog.py` and `build_index.py` (with
     `--no-sqlite` under `--ci`) once each, then `git status --porcelain` must
     be empty
- That last run catches hand edits to `talks.json` and `talks/`, and
  nondeterminism against the committed build. Every failure prints the rule it
  enforces and why, in two lines, so the message is the doc.
- `.github/workflows/tests.yml` calls `python3 tools/verify.py --ci` instead of
  its own step list. `tools/refresh_local.sh` calls `verify.py` instead of its
  suite loop.
- Proof of teeth: in a scratch worktree, hand-edit one record in
  `data/talks.json`, and separately make a dict iterate in set order. Each must
  make `verify.py` fail with its rule's message. Paste both messages into the
  row.
- `specs/publishing.md` "Verifying a change" becomes one line:
  `python3 tools/verify.py`.

Scope: `tools/verify.py tools/build_index.py tools/refresh_local.sh tools/check_specs.py tools/fixtures/** .github/workflows/tests.yml DOCS P`.
Fast: `VERIFY`. Red first: no. Review: wave (verify.py becomes the gate for
everything after it).
Stop and ask if: `refresh_docs.py --check` fails on `main` before any change
(that would be stale numbers that predate this plan).

## Session 26: fetcher guards   (est. 40k, bead atu-wsq.7)

/goal Session 26 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S26` line from the session's gate command run after that commit, row S26 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets (each turns a `specs/transcripts.md` rule into code; read its "How"):
1. `fetch_transcripts.py` exits with a message on every route when `CI` or
   `GITHUB_ACTIONS` is set.
2. When yt-dlp cannot be imported and `tools/.venv/bin/python` exists, it
   re-execs itself into that interpreter.
3. A miss reason type: only facts about the video can be written to
   `_misses.json`. A blocked, account or transient error, or HTTP 402, raises
   instead.
4. After a run that wrote files, it prints the follow-up
   `sync_catalog.py && build_index.py` line.
- Red first: tests for 1-3 in `test_fetch_transcripts.py`, run offline with
  mocks. `GATE --expect-red`.
- Delete the four rules from `specs/transcripts.md` (now code) and note it in
  the row.

Scope: `tools/fetch_transcripts.py tools/test_fetch_transcripts.py tools/atu.py DOCS P`.
Tests: `tools/test_fetch_transcripts.py`. Fast: `cd tools && python3 test_fetch_transcripts.py`. Red first: yes.

## Session 27: tools/test_contracts.py   (est. 35k, bead atu-wsq.8)

/goal Session 27 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S27` line from the session's gate command run after that commit, row S27 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets (the executable form of `specs/skill.md` and the cross-domain rows of
`specs/ARCHITECTURE.md`):
- Every `query.py`/`excerpt.py` flag, output string and JSON key that `SKILL.md`
  relies on exists. Parse `--help`, and run against the committed data
  read-only.
- `query.py --json` is a bare array with the documented keys.
- Every per-talk key that `index.html` reads exists in `search-meta.json` and
  `tindex/`.
- Every path that `assemble_site.sh` copies exists.
- Proof: rename one flag that `SKILL.md` uses, in a scratch copy, and the test
  fails with a message naming `SKILL.md`.

Scope: `tools/test_contracts.py tools/verify.py tools/fixtures/** DOCS P`.
Tests: `tools/test_contracts.py`. Fast: `python3 tools/verify.py`. Red first: no.

## Milestone M21: leg 1 review   (est. 60k, bead atu-wsq.22)

/goal Milestone M21 of plans/retire-specs.goal.md is done: the transcript shows a `GATE PASS unit=M21` line from the milestone's gate line, or a `GATE FAIL` whose repair tasks are written as new rows in plans/retire-specs.progress.md and committed, and the final message summarises the verdict and prints the push and PR commands for the maintainer (D1). Or stop after 40 turns.

Criteria: write `.lh/M1.criteria.md` from the brief's Done-when items 2, 4, 5
and 7, D1-D5, and the S21-S27 proofs in the progress file. Gate: base = plan
base, scope = the union of the S21-S27 scopes, fast `VERIFY`, `--review
.lh/M1.criteria.md`. Also check that every `done` row's gate tree equals
`git rev-parse <commit>^{tree}`, and clean up the Lessons.

## Session 28: uniform headers, check_docs.py   (est. 45k, bead atu-wsq.10)

/goal Session 28 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S28` line from the session's gate command run after that commit, row S28 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Branch `refactor/retire-specs-2` from `main` after leg 1 is merged (D1).
- `tools/check_docs.py` = `check_specs.py` plus these checks:
  - every `tools/*.py`, `tools/*.sh` and `index.html` has the D2 header;
  - no `file.py:N` citations in agent-facing docs;
  - no spec over 500 lines.

  Keep the spec-map checks until S39. Delete `check_specs.py`, and
  `verify.py` and `FULL` pick up `check_docs.py`.
- Give every tool the D2 header. Content comes from the module's current
  docstring and its spec's "What" and "How"; do not delete spec text yet. Start
  with the short ones: `atu.py`, `check_registry.py`, `refresh_docs.py`,
  `build_index.py`, `agenda.py`, `import_kb.py`.

Scope: `tools/*.py tools/*.sh tools/uitest/*.js index.html .github/workflows/tests.yml DOCS P`.
Fast: `VERIFY`. Red first: no.

## Session 29: docs/DECISIONS.md and recipes   (est. 30k, bead atu-wsq.11)

/goal Session 29 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S29` line from the session's gate command run after that commit, row S29 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- `docs/ARCHITECTURE.md`'s section "Design decisions worth not relitigating"
  becomes `docs/DECISIONS.md`, with stable heading slugs so code can cite
  `docs/DECISIONS.md#<slug>`.
- The text before that section restates the specs: delete it, and with it
  `docs/ARCHITECTURE.md`.
- Recipes go into `CONTRIBUTING.md`:
  - adding a conference;
  - redoing a broken agenda seed without losing enriched descriptions;
  - the post-deploy Pages smoke and size check.
- Fix all links (`grep -rn 'docs/ARCHITECTURE'`).

Scope: `DOCS P`. Fast: `VERIFY`. Red first: no. Discussion: no.

## Session 30: retire data-model.md   (est. 35k, bead atu-wsq.12)

/goal Session 30 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S30` line from the session's gate command run after that commit, row S30 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec" (Rules).
- Owners: `atu.py`, `sync_catalog.py`, `check_registry.py`. The record and CSV
  fields become the field list that `test_contracts.py` checks, not prose.
- The derivation rules (speakers, topics, year, the AI filter) go into
  `sync_catalog.py`'s header.

Scope: `RETIRE` = `tools/*.py tools/*.sh tools/uitest/*.js index.html .claude/skills/** .agents/** .github/** DOCS P`. Fast: `VERIFY`.

## Session 31: retire catalog-sync.md   (est. 45k, bead atu-wsq.13)

/goal Session 31 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S31` line from the session's gate command run after that commit, row S31 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec".
- `agenda.py`'s header takes the matching rules 1-10 and the never-guess
  rationale. Per-adapter DOM and JSON detail goes into each parser's docstring.
- `sync_catalog.py`'s header (and its docstrings, every function) takes:
  - the seed-deletion trap;
  - the `first: N` window;
  - the hold on a shrinking listing.
- The add-a-conference recipe is in `CONTRIBUTING.md` (S29); link it.

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 32: retire transcripts.md and transcripts-generate.md   (est. 45k, bead atu-wsq.14)

/goal Session 32 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S32` line from the session's gate command run after that commit, row S32 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec"; retire both specs together.
- `fetch_transcripts.py`'s header and docstrings take:
  - the route ladder;
  - the four failure classes;
  - the per-IP quota and the egress pool;
  - the corporate-VPN probe trap;
  - the 12 `hi` talks;
  - the Supadata generate billing semantics (202/206/403/404/407/408) and the
    credit ledger.

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 33: retire search-cli.md and skill.md   (est. 35k, bead atu-wsq.15)

/goal Session 33 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S33` line from the session's gate command run after that commit, row S33 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec".
- The `query.py` and `excerpt.py` headers take:
  - the query language;
  - ranking;
  - the `DB_SCHEMA_VERSION` bump rule;
  - excerpt budgets;
  - that `-n` means different things in different commands.
- `skill.md`'s couplings are `test_contracts.py` now (S27). Check each one and
  add the missing ones. `SKILL.md` itself stays.

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 34: retire search-browser.md   (est. 30k, bead atu-wsq.16)

/goal Session 34 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S34` line from the session's gate command run after that commit, row S34 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec".
- `index.html`'s header comment takes:
  - tokens, never substrings;
  - `replaceState`, never `pushState`;
  - the `[hidden]` reset;
  - the `w` gate;
  - the 6 MiB trigger.
- `build_index.py`'s header takes the shard and meta formats.
- `tools/uitest/run.js`'s header takes the suite conventions.
- Run the UI suite (Shared definitions).

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 35: retire semantic.md   (est. 25k, bead atu-wsq.17)

/goal Session 35 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S35` line from the session's gate command run after that commit, row S35 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec".
- The `semantic.py` and `build_embeddings.py` headers take:
  - the row-order contract;
  - the `LAYER_VERSION` bump;
  - pinned wheels;
  - fusing the lexical head;
  - graceful absence.
- "Keep the stdlib half stdlib" becomes a test: import `semantic.py` with numpy
  blocked.

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 36: retire publishing.md   (est. 35k, bead atu-wsq.18)

/goal Session 36 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S36` line from the session's gate command run after that commit, row S36 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: follow "Retiring a spec".
- `verify.py` owns the verification order.
- `refresh_local.sh`'s header owns:
  - the refresh steps;
  - the coverage gate;
  - the open-PR guard;
  - the budget.
- `CONTRIBUTING.md` owns:
  - local setup;
  - secrets (both locations);
  - git conventions;
  - what is committed and what is ignored.
- `refresh_docs.py` owns which doc carries which number.

Scope: `RETIRE`. Fast: `VERIFY`.

## Session 37: index.html filter table   (est. 40k, bead atu-wsq.9)

/goal Session 37 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S37` line from the session's gate command run after that commit, row S37 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Today a new filter touches six places in `index.html`. Replace them with one
  declarative table inside the page that drives the facet, its URL state, the
  counts and the ranking hooks. The page stays one file with no build step.
- Proof: a dummy filter added with one table entry in a scratch copy (show the
  diff), and the UI suite with unchanged check and skip counts.

Scope: `index.html tools/uitest/** DOCS P`. Fast: `VERIFY`.
Stop and ask if: a filter cannot fit the table without a special case in more
than one place.

## Session 38: search-meta.json under 6 MiB   (est. 40k, bead atu-wsq.4)

/goal Session 38 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S38` line from the session's gate command run after that commit, row S38 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- `query.py --stats` reports `data/search-meta.json` over the 6 MiB trigger.
  `META_DESC_CHARS` has been halved three times already. Move the descriptions
  out of search-meta into the shards, which `index.html` loads on demand.
- The browser and the CLI must still agree (`suite-ranking`). Run `IDEM` and
  `refresh_docs.py`, and run the UI suite.

Scope: `tools/build_index.py tools/query.py tools/excerpt.py tools/test_*.py tools/fixtures/** tools/uitest/** index.html data/** talks/** DOCS P`.
Fast: `VERIFY`. Review: wave (data and UI).
Stop and ask if: the move needs a second network request before the first
result list renders.

## Session 39: delete the spec map   (est. 30k, bead atu-wsq.19)

/goal Session 39 of plans/retire-specs.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S39` line from the session's gate command run after that commit, row S39 of plans/retire-specs.progress.md is filled in (status, peak, commit, gate tree, proof) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets (one commit):
- Delete `specs/README.md` and `specs/ARCHITECTURE.md`; `specs/` is now gone.
- Remove the spec-map checks from `check_docs.py`; it keeps the header checks.
- Add the cross-domain coupling table to `AGENTS.md`. Each row names the
  contract test that enforces it. `AGENTS.md` stays at most about 40 lines.
- Remove every remaining `specs/` reference: CONTRIBUTING, README, GUIDE,
  `SKILL.md`, `.github` templates, the review-wave criteria. `grep -rn 'specs/'`
  may find only CHANGELOG, HISTORY and `plans/` records.

Scope: `tools/*.py tools/*.sh .claude/skills/** .agents/** .github/** DOCS P`.
Fast: `VERIFY && test ! -e specs`. Review: wave.

## Milestone M22: the whole plan   (est. 60k, bead atu-wsq.23)

/goal Milestone M22 of plans/retire-specs.goal.md is done: the transcript shows a `GATE PASS unit=M22` line from the milestone's gate line, or a `GATE FAIL` whose repair tasks are written as new rows in plans/retire-specs.progress.md and committed, and the final message summarises the verdict and prints the push and PR commands for the maintainer (D1). Or stop after 40 turns.

Criteria: write `.lh/M2.criteria.md` from the brief's whole "Done when" list
and D1-D5. Gate: base = plan base, scope = the union of every scope, fast
`VERIFY && test ! -e specs`, `--review .lh/M2.criteria.md`. Then:
- run the UI suite;
- check the gate trees;
- check that the deferred re-audit bead atu-wsq.20 says where the audit
  baseline lives.
