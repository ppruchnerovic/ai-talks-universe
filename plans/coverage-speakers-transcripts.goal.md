# Goal file: close the speaker and transcript gaps for 2026

Plan: `plans/coverage-speakers-transcripts.md` (the brief; read it
first in every session, it carries the hard rules and the "Done when").
Progress: `plans/coverage-speakers-transcripts.progress.md`.
Method: tier 2, one `/goal` per session; continue with
`/long-horizon next plans/coverage-speakers-transcripts.goal.md`.
Plan base: `791d0ed37` (main when the plan was written).
The plan files lived in `.claude/prompts/` until after M1 and now live in
`plans/`. Session scopes name `plans/**`; a milestone diffs from the plan base,
so its scope names both `.claude/prompts/**` and `plans/**`.
Milestones: after S2 (M1), after S5 (M2), after S8 (M3, the end of the plan).
Turn backstop: 60 per session, 40 per milestone.

## Decisions (defaults; change them in this file before the session that uses them)

- **D1 PRs:** one branch and PR per session (step 2 = S2-S5, step 3 = S6-S8).
  Branch from `main` if the previous PR is merged, else stack on the previous
  branch and open the PR against it.
- **D2 Which conferences get an adapter:** the 14 in the brief's gap list plus
  any other with ≥25 2026 talks without speakers in the S1 report.
- **D3 Matching:** exact normalised title; date (and speaker, where the agenda
  has one) only to break ties. Ambiguous or near-miss → unmatched report, never
  a seed entry. One exception, decided by the maintainer on 2026-12-09 for
  ai-devcon-tessl (S3): an upload title that YouTube cut at its 100-character
  limit may match the start of the agenda title, under the conditions in S3's
  "Maintainer's answer". A second exception, decided on 2026-12-09 for the
  Sched conferences kubecon, lf-ai-dev and mcp-dev-summit (S4): an upload
  title cut with "..." before its speaker names may match the start of the
  agenda title, under the conditions in S4's "Maintainer's answer". Reworded
  titles still never match.
- **D4 Supadata spend:** no paid call before S7's price check. S7 may do at most
  one 1-video smoke run (pre-approved 2026-11-09). S8: 5-video pilot, then
  batches up to 300 credits a day; the spend is pre-approved (2026-11-09) up to
  that cap, so no session waits for an OK. The "Stop and ask" lines of S7 and
  S8 still apply. **S7's price check fired (2026-12-09):** generate costs 2
  credits a minute, and the 52 non-members-only 2026 misses are 1,292 minutes
  (~2,584 credits, not ≤300). S7 built the route without spending; **S8 must
  not spend until the maintainer has answered** which misses to transcribe
  (options A-D in the S7 progress row) and written the answer here.
  **Maintainer's answer (2026-12-10): option B, Tier 1 only.** S8 generates
  exactly these 11 videos, 304 min, **622 credits** (2 credits a started
  minute per video), and no other miss:
  - code-with-claude (5): `GMIWm5y90xA` opening keynote (96), `tuY2ChJIx48`
    Beyond the basics with Claude Code (96), `wI0ptqCSL0I` Stop babysitting
    your agents (76), `7xco5Qd2Oo8` Dario & Daniela Amodei (68), `OFDm3T7pVlc`
    Building AI-native (58).
  - the-ai-conference (6): `WfxMx1WgerM` Ion Stoica (50), `GU9msk_eH7w` Peter
    Norvig (42), `J6eJbzBUk9w` Sergey Levine (30), `Wh2nMuEb83o` Chris Lattner
    (32), `eC0gKKFa-1M` Emmanuel Ameisen (22), `YOxsU2HBjaI` Yegor
    Denisov-Blanch (52).

  The other 41 stay misses with their caption detail ("Subtitles are disabled
  for this video"), which is a fact about the video, so S8's "every 2026 miss
  ends fetched or with a fact" holds for them. Two of the 41 are re-uploads:
  `Wiy2TLAij4s` (= `GU9msk_eH7w`, Norvig) and `2DnVMXcOkY4` (= `L0ONcTxWybQ`,
  AI regulation panel); S8 lists them in `docs/TODO.md` and does not buy them.
  The fetcher cannot pick videos: `--limit` takes the first N in (priority,
  longest first) order, which on the-ai-conference would buy the Startup
  Showdown and the panels. So S8 first adds a repeatable `--video ID` filter
  (red first, tests in `test_fetch_transcripts.py`) and spends only through
  it. The 300-credit daily cap still holds (about 3 days of batches); the
  pilot is the five cheapest of the 11 (`eC0gKKFa-1M`, `J6eJbzBUk9w`,
  `Wh2nMuEb83o`, `GU9msk_eH7w`, `WfxMx1WgerM`: 176 credits). Any spend beyond
  these 11 is a new question to the maintainer.
  **One-time cap exception (maintainer, 2026-12-10):** after day 1 (7 of 11,
  296 credits), the last four code-with-claude videos (326 credits) are
  bought the same day, so 2026-12-10 spends the whole 622; the 300-a-day
  cap applies again afterwards.
- **D5 Coverage report:** extend `tools/refresh_report.py` (no new tool).
- **D6 Restricted sites:** S2's research flags robots.txt or terms problems;
  stop and ask before fetching any flagged site. Answered by the maintainer on
  2026-11-10 for the five sites S2 flagged, so no session stops for these:
  - tessl.io: never fetch it again. Read ai-devcon-tessl's agenda from the
    Sessionize API only; the two Sessionize URLs in `ai-conferences.md` stay.
  - blackhat.com: skip. No adapter; write the reason in `ai-conferences.md`.
  - claude.com/code-with-claude: skip, same.
  - wearedevelopers.com: skip, same.
  - MLOps World: never fetch the Whova embeds; use
    torontomachinelearning.com/speakers/ only.
  A site flagged later still means stop and ask.

## Shared definitions (every session uses these)

`GATE` = `~/.claude/skills/long-horizon/scripts/gate.sh`

`FULL` (regression proof, run from the repo root; it runs every `test_*.py`, so
suites added by S1/S2 are picked up without editing this line):

```
cd tools && python3 check_registry.py && python3 check_specs.py && for t in test_*.py; do python3 "$t" >/dev/null || { echo "FAIL $t"; exit 1; }; done && cd .. && ruff check .
```

`IDEM` (idempotence proof for every session that changes data; offline):

```
( cd tools && for i in 1 2; do python3 sync_catalog.py >/dev/null && python3 build_index.py >/dev/null || exit 1; done && test -z "$(git status --porcelain)" )
```

`IDEM` runs in a subshell on purpose: the gate lines chain it as
`<IDEM> && cd tools && ...`, which only works when it leaves the directory alone.

UI suite: `cd tools/uitest && node run.js` takes about 4 minutes. Run it in
every session that changes data or the UI, and write its check count **and skip
count** into the progress row. It is not part of the gate; milestones compare
the skip counts.

## Rules for every session

- Start: `source ~/.bash_profile`; read `AGENTS.md`, `specs/README.md`, then only
  the specs this session's bullets name. Re-measure; never quote counts from
  memory (`python3 tools/query.py --stats`, and the coverage report once S1 lands).
- Commits: Conventional Commits `<type>(<scope>): <summary>`, ≤72 chars,
  imperative. **No AI trailers** (no Co-Authored-By): the repo hook enforces this
  and it overrides the global attribution reminder. `publishing.md` §"Git
  conventions" still describes the older plain-sentence style; the hook wins.
- Never merge your own PR. Add a `CHANGELOG.md` entry under *Unreleased*. PR
  body follows `.github/PULL_REQUEST_TEMPLATE.md` (Summary / Changes / Testing)
  and pastes the coverage report from S1 on.
- Data change: run `IDEM`, then `python3 tools/refresh_docs.py`, then commit.
- A new `tools/*.py` must be named in a spec (`check_specs.py`). A new
  `test_*.py` must also be added to the suite chain in `specs/publishing.md`
  §"Verifying a change", `docs/STATE.md`, `docs/GUIDE.md`, `CONTRIBUTING.md`
  and `.github/workflows/tests.yml`.
- HTTP for agenda and transcript sites: cache responses under
  `~/.cache/ai-talks-universe/` (outside the repo, so nothing ignored leaks into
  the tree), use the repo's existing honest UA, ≥1 s between requests. Tests use
  trimmed fixtures in `tools/fixtures/` and never the network.
- Heavy output (site exploration, `playwright-cli`, WebFetch, whole diffs) goes
  to subagents that return ≤1k-token verdicts in a fixed bullet shape.
- Around 150k context: finish the unit, fill the progress row, commit; do not
  start the next unit.

---

## Session 1: coverage report   (est. 95k, branch `feat/coverage-report`)

/goal Session 1 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S1` line from the session's gate command run after that commit, row S1 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next session's /goal line from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- The branch `feat/coverage-report` exists and its first commit holds
  the plan files (brief, goal file, progress file). Work on it.
- Baseline: run `FULL` once on the untouched tree; write any failing lines to
  `.lh/baseline.txt` (expected: empty) and the per-suite counts to the S1 Notes.
- Extend `tools/refresh_report.py` (D5): a per-conference table for
  `year == 2026`: talks, no speakers, no transcript, and the transcript gap split
  into `miss` (in `_misses.json`), `members-only` (a miss whose detail says 403 /
  members-only, as goto's do; read the actual detail strings first), and
  `pending` (neither). Sort by speaker gap. Add a totals row. Offline and
  deterministic: the same input gives byte-identical output.
- Wire it into `tools/refresh_local.sh` so the daily refresh PR body contains the
  table (the report already reaches the body through `-o "$REPORT"`; confirm how)
  and keep the rc semantics: coverage gaps must **not** change the exit code.
- Tests: new `tools/test_refresh_report.py` with a small in-memory corpus
  (sorting, the three reasons, determinism, the 2026 filter). Add it to the
  suite chain everywhere (see Rules).
- Spec: the `refresh_report.py` row and the refresh flow in
  `specs/publishing.md`; the first real numbers in the `docs/STATE.md` state table.
- Red first: a test-author subagent writes `test_refresh_report.py` from these
  bullets only; `GATE --expect-red`; commit `test(report): ... (red)`.

Proof commands: `cd tools && python3 refresh_report.py -o /tmp/r1.md && python3 refresh_report.py -o /tmp/r2.md && cmp /tmp/r1.md /tmp/r2.md` → no output, and the table is in `/tmp/r1.md`.
Gate:
```
GATE --unit S1 --base 791d0ed37 --red <red commit> \
  --scope "tools/refresh_report.py tools/test_refresh_report.py tools/refresh_local.sh specs/** docs/** CHANGELOG.md CONTRIBUTING.md README.md .github/workflows/tests.yml plans/**" \
  --tests "tools/test_refresh_report.py" \
  --fast "cd tools && python3 test_refresh_report.py" --full "<FULL>" --baseline .lh/baseline.txt
```
Red first: yes. Review wave: milestone only.
Stop and ask if: the `_misses.json` details do not separate members-only from
other misses without guessing.
Manual QA after this session: the next daily refresh PR body shows the table
(needs the timer on your machine).

## Session 2: matcher, site research, the-ai-conference   (est. 110k, may run long; branch `feat/agenda-matcher`)

/goal Session 2 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S2` line from the session's gate command run after that commit with `--review`, row S2 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next /goal line (Milestone M1) from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Specs: `data-model.md` (speakers, seeds), `catalog-sync.md` (sources, seeds,
  `import_kb.py`). Read `tools/import_kb.py` and `sync_seeds` /
  `enumerate_seed` / `merge_source` in `tools/sync_catalog.py`.
- **Verify before building** (`# UNVERIFIED` when the plan was written): a seed
  is a `videos` source and merges into the catalogue by `video_id`. Confirm that
  (a) a seed entry for a video already enumerated from a channel or playlist sets
  `speakers` in `talks.json`, and (b) the seed's speakers survive a later
  `sync_catalog.py --refresh` of that channel. If not, make the smallest change
  (for example a speakers-only seed field) and spec it.
- qcon-infoq: find out why 126 2026 talks have no speakers despite `infoq.py`.
  Fix it if it is a bug; otherwise record the reason in `ai-conferences.md`.
- Site research: one subagent per conference (D2: the-ai-conference,
  ai-devcon-tessl, ai-council, ray-summit, black-hat, kubecon, lf-ai-dev,
  mcp-dev-summit, code-with-claude, mlops-world-tmls, owasp-genai,
  ai-dev-deeplearning, pydata, ai-engineer, wearedevelopers, plus any other with
  ≥25 gaps). Each returns: the agenda URL of the 2026 edition(s), platform
  (Sched / Sessionize / custom / none), the JSON endpoint if any, whether it needs
  JS, the robots.txt and terms verdict, and the fields available (title,
  speakers, date, video link). Write one line each into `ai-conferences.md`
  (keep `check_registry.py` green).
- Shared module `tools/agenda.py`: title normalisation, matching (D3), a seed
  writer in the `data-model.md` format, and an unmatched report (sessions without
  a talk, talks without a session) per conference. Name it in `catalog-sync.md`.
- First adapter: the-ai-conference. Fixture in `tools/fixtures/agenda/`, tests
  in new `tools/test_agenda.py` (add it to the suite chain everywhere).
- Run it for real (2026 edition only), write the seed, register the source in
  `conferences.json`, then `IDEM`, `refresh_docs.py`, uitest.
- Red first: a test-author subagent writes the matcher tests (exact match,
  ambiguous duplicates, near-miss titles staying unmatched, 2026 only).
- Write `.lh/S2.criteria.md`: the brief's "never guess a match" rule, D3, the
  seed override check, the 2026-only scope.

Proof commands: `IDEM` → exit 0; `cd tools && python3 refresh_report.py` → the-ai-conference's speaker gap drops (record before and after).
Gate:
```
GATE --unit S2 --base <S1 done commit> --red <red commit> \
  --scope "tools/agenda.py tools/test_agenda.py tools/test_speakers.py tools/fixtures/** tools/sync_catalog.py tools/infoq.py tools/import_kb.py conferences.json ai-conferences.md data/** talks/** specs/** docs/** CHANGELOG.md CONTRIBUTING.md README.md .github/workflows/tests.yml plans/**" \
  --tests "tools/test_agenda.py tools/test_speakers.py tools/test_infoq.py" \
  --fast "<IDEM> && cd tools && python3 test_agenda.py" --full "<FULL>" --baseline .lh/baseline.txt \
  --review .lh/S2.criteria.md
```
Red first: yes. Review wave: yes (it writes the field both rankers weight 4x).
Stop and ask if: a site's robots.txt or terms forbid fetching the agenda (D6);
the seed override check fails and the fix reaches beyond the seed path of
`sync_catalog.py`; a seed would remove speakers a talk already has.
Manual QA after this session: spot-check 10 matched the-ai-conference talks
against the site.

## Milestone M1: cumulative review of S1-S2   (est. 60k)

/goal Milestone M1 of plans/coverage-speakers-transcripts.goal.md is done: the transcript shows a `GATE PASS unit=M1` line from the milestone's gate line, or a `GATE FAIL` whose repair tasks are written as new rows in plans/coverage-speakers-transcripts.progress.md and committed, and the final message summarises the verdict and prints the next /goal line. Or stop after 40 turns.

Criteria: write `.lh/M1.criteria.md` from the brief's step 1 and step 2 rules,
D1-D6, and the S1/S2 proof results in the progress file.
Gate:
```
GATE --unit M1 --base 791d0ed37 --scope "<union of the S1 and S2 scopes>" \
  --fast "<IDEM>" --full "<FULL>" --baseline .lh/baseline.txt --review .lh/M1.criteria.md
```
Also: run the uitest and compare the skip count with S1; clean up Lessons;
check that every `done` row's Gate tree equals `git rev-parse <commit>^{tree}`.

## Session 3: ai-devcon-tessl, ai-council, ray-summit   (est. 100k, branch `feat/agenda-tessl-council-ray`)

/goal Session 3 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S3` line from the session's gate command run after that commit, row S3 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next session's /goal line from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Use the S2 research lines in `ai-conferences.md`; re-open a site only through
  a subagent. Reuse `tools/agenda.py`; one adapter per platform, not per site.
- For each conference: adapter, fixture, tests in `test_agenda.py`, a real run on
  the 2026 edition, the seed, its source in `conferences.json`, and the
  unmatched report in the PR body. A site with no usable agenda gets its reason
  in `ai-conferences.md`.
- If the offline-suites line of `.github/PULL_REQUEST_TEMPLATE.md` still differs
  from the suite chain in `specs/publishing.md` §"Verifying a change", make it
  match (left over from S1 and S2: it lacks `test_refresh_report` and
  `test_agenda`). `publishing.md` asks for the two to change together.
- `IDEM`, `refresh_docs.py`, uitest.

Proof commands: `IDEM` → exit 0; `cd tools && python3 refresh_report.py` → before/after for each of the three.
Gate:
```
GATE --unit S3 --base <S2 done commit> \
  --scope "tools/agenda.py tools/test_agenda.py tools/fixtures/** conferences.json ai-conferences.md data/** talks/** specs/** docs/** CHANGELOG.md .github/PULL_REQUEST_TEMPLATE.md plans/**" \
  --tests "tools/test_agenda.py" \
  --fast "<IDEM> && cd tools && python3 test_agenda.py" --full "<FULL>" --baseline .lh/baseline.txt
```
Red first: no (fixture tests come with each adapter). Review wave: milestone only.
Stop and ask if: robots or terms forbid (D6); fewer than half of a conference's
agenda sessions match (look for a title-format problem; the bar stays exact).

Maintainer's answer (2026-12-09) to the first attempt's stop-and-ask
(ai-devcon-tessl, 46 of 116; work so far in `baa079194`, row S3 Notes). Resume
from there; ai-council and ray-summit are done. For ai-devcon-tessl:
1. Add the "Speaker[s]: Title" byline (colon instead of " - ") to
   `tessl_variants`, with the same speaker-prefix check. A dry run gave +3
   (Guy Podjarny, Ray Myers, Steve Yegge, NYC uploads). Exact title.
2. Strip an edition suffix that YouTube's 100-character limit cut off (a title
   of 95 to 100 characters ending in " -" or in the start of a known suffix,
   such as " - AI Native DevCo" or " - AI N"), only together with a checked
   speaker prefix. The dry run gave +7 (Batey, Burrows, Trieloff, Marsden,
   Lopopolo, Jourdan/Rohrer/Reznik, Dubnov). Exact title.
3. D3 exception: when the upload title is 95 to 100 characters long and its
   speaker prefix checks out, the rest of the title (at least 30 characters,
   normalised) may match the start of the agenda title of a session by the
   same speaker(s). It counts only if exactly one session qualifies and that
   session has no other candidate; otherwise it is reported as unmatched. It
   never applies without a checked speaker prefix. The dry run gave +3
   (Maleix, Roberts, Walter). With 1-3 the count was 59 of 116.
Each rule needs red checks in `test_agenda.py`: one pair it accepts, and at
least one it rejects (wrong speaker, title under 95 characters, two sessions
qualify). Then seed ai-devcon-tessl
(`python3 agenda.py ai-devcon-tessl`, register the Sessionize source in
`conferences.json` as the row's Notes say) even if the count stays below half,
and do not stop again for it. Give the reworded NYC uploads and the London
sessions with no upload a written reason in `ai-conferences.md`, and update
`catalog-sync.md` for the three rules and the D3 exception. Do not use
Supadata for this (D4): titles and descriptions are already in
`data/talks.json`. The 4 tessl matches withheld as `would-remove-speakers`
stay withheld (left for a later unit that covers `sync_catalog.py`).

## Session 4: black-hat and the Sched adapter   (est. 100k, branch `feat/agenda-blackhat-sched`)

/goal Session 4 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S4` line from the session's gate command run after that commit, row S4 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next session's /goal line from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: as Session 3, for black-hat and one shared Sched adapter used by
kubecon, lf-ai-dev and mcp-dev-summit (2026 editions only; KubeCon has several
2026 events, so match each event against its own playlist or edition).
Proof commands and gate: as Session 3, with `--unit S4 --base <S3 done commit>`.
Red first: no. Review wave: milestone only.
Stop and ask if: as Session 3.

Maintainer's answer (2026-12-09) to the first attempt's stop-and-ask (the
Sched agendas match under half; work so far in `5048c0156`, row S4 Notes;
dry run `.lh/S4/cutrule-dryrun.py`). Resume from there. For kubecon,
lf-ai-dev and mcp-dev-summit:
1. Allow the "..." rule (D3 exception): an upload "Head... Names" may match
   a session only if all of these hold: the normalised Head is at least 30
   characters long and is the start of the session's bare agenda title; every
   name after "..." is one of that session's speakers, each a different one;
   the date and edition guards hold; exactly one session qualifies; and no
   other upload is a candidate for that session. Otherwise it is reported as
   unmatched. No "..." and no names means no start match.
2. Names may be short: the full name, or "First L" (the first name equal and
   the surname starting with the initial, e.g. "Ajay K" for Ajay Sundar
   Karuppasamy). A last name cut off by the title limit ("Leona", "Viktó")
   counts only as the start of a speaker's first name. Names only reject,
   never make a pair. The dry run gave kubecon +76, lf-ai-dev +21,
   mcp-dev-summit +9, and the maintainer read the 15 pairs that short names
   add (all right).
3. Seed all three even if they stay below half of their agenda sessions, and
   do not stop again for it. Give the unmatched sessions, the reworded MCP
   clips and the KubeCon co-located events page (403) a written reason in
   `ai-conferences.md`.
The rule needs red checks in `test_agenda.py`: a pair it accepts (full names
and short names), and pairs it rejects (a wrong name, Head under 30
characters, two sessions qualify, two uploads for one session, wrong
edition). Then: seed the three, register each seed source in
`conferences.json`, update `catalog-sync.md` for the rule and the exception,
`IDEM`, `refresh_docs.py`, uitest, the review discussion and the gate.

## Session 5: code-with-claude, mlops-world-tmls, owasp-genai, ai-dev-deeplearning, pydata, then the rest   (est. 110k, branch `feat/agenda-remaining`)

/goal Session 5 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S5` line from the session's gate command run after that commit, row S5 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next /goal line (Milestone M2) from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: as Session 3, for the five named conferences, then ai-engineer,
wearedevelopers (already seeded through `import_kb.py`: find out why 52 still
have no speakers) and any other conference D2 adds. When this session ends,
every conference in the gap list has an adapter or a written reason in
`ai-conferences.md`. If the list does not fit, add a row S5b to the progress
file for the rest instead of running past 150k.
Proof commands and gate: as Session 3, with `--unit S5 --base <S4 done commit>`.
Red first: no. Review wave: milestone only.
Stop and ask if: as Session 3.

Maintainer's answer (2026-12-09) to the first attempt's stop-and-ask
(ai-engineer 272 of 865, pydata 132 of 295; work so far up to `6656110ce`,
row S5 Notes; dry runs `.lh/S5/s5-ai-engineer.md`, `s5-pydata.md`). Resume
from there; mlops-world-tmls is seeded and the written reasons are done.
Seed ai-engineer and pydata even though they stay below half of their agenda
sessions, for the same reason as the Sched three in S4: the corpus holds only
part of these agendas, and the match is still the exact title, with the
checks the adapters already have. This is not a D3 exception: no new title
rule, no wider match. Re-seed from the dry runs (263 and 129 entries), register
both seed sources in `conferences.json`, then `IDEM`, `refresh_docs.py`,
uitest, the review discussion and the gate. Do not stop again on the match
rate for these two. S5b (devoxx, berkeley-agentic-ai-summit) stays its own
row; it is not part of this resume.

## Milestone M2: cumulative review of S3-S5 (speaker phase)   (est. 60k)

/goal Milestone M2 of plans/coverage-speakers-transcripts.goal.md is done: the transcript shows a `GATE PASS unit=M2` line from the milestone's gate line, or a `GATE FAIL` whose repair tasks are written as new rows in plans/coverage-speakers-transcripts.progress.md and committed, and the final message summarises the verdict and prints the next /goal line. Or stop after 40 turns.

Criteria: `.lh/M2.criteria.md` = the brief's step 2, the speaker part of "Done
when" (every gap-list conference has an adapter or a written reason), D2, D3,
and the S3-S5 proofs.
Gate: as M1, with `--unit M2`, the union of the S1-S5 scopes plus
`.claude/prompts/**`, and
`--review .lh/M2.criteria.md`.
Also: uitest skip count vs M1; clean up Lessons; check the Gate trees.

## Session 6: retry misses, official-site transcripts   (est. 70k, branch `feat/site-transcripts`)

/goal Session 6 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S6` line from the session's gate command run after that commit, row S6 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next session's /goal line from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- Spec: `transcripts.md` (route ladder, failure classes, quota).
- `tools/.venv/bin/python fetch_transcripts.py --probe`, then in the background
  (watch with Monitor): `tools/.venv/bin/python fetch_transcripts.py --source youtube --retry-misses --min-year 2026`.
  Read the `detail` of every remaining miss; list them by class in the progress Notes.
- For each conference with misses (the-ai-conference first), a subagent checks
  whether its official site publishes transcripts. Where one does, add a route
  modelled on `tools/infoq.py` (`timing: "estimated"` unless the site gives
  timestamps), with fixture tests, and spec it in `transcripts.md`. Where none
  does, say so in `ai-conferences.md`.
- goto's members-only misses stay as they are.
- `IDEM`, `refresh_docs.py`.

Proof commands: `IDEM` → exit 0; `cd tools && python3 refresh_report.py` → the 2026 transcript gap is no larger than at S1, with its split by reason.
Gate:
```
GATE --unit S6 --base <S5 done commit> \
  --scope "tools/*.py tools/fixtures/** conferences.json ai-conferences.md data/** talks/** specs/** docs/** README.md CHANGELOG.md CONTRIBUTING.md .github/workflows/tests.yml plans/**" \
  --tests "tools/test_*.py" \
  --fast "<IDEM> && cd tools && python3 test_fetch_transcripts.py" --full "<FULL>" --baseline .lh/baseline.txt
```
Red first: no. Review wave: milestone only.
Stop and ask if: `--probe` says the network is unusable (never record a network
failure as a miss); a site forbids fetching (D6).

## Session 7: `--source supadata-generate` route   (est. 100k, branch `feat/supadata-generate`)

/goal Session 7 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S7` line from the session's gate command run after that commit with `--review`, row S7 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next session's /goal line from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- A subagent reads Supadata's current docs for `mode=generate`: request shape,
  async job polling, response segments (per-segment timestamps or not?), error
  codes, and the price per video or per minute. It returns a ≤1k summary with
  the doc URLs; record it in `transcripts.md`.
- Add `supadata-generate` to the `--source` choices in
  `tools/fetch_transcripts.py`. It never runs under `auto`/`exact`, in CI or in
  `refresh_local.sh`, and it refuses to run without `--limit`. Spend goes to
  `~/.config/ai-talks-universe/credits-YYYY-MM.log` in the native route's
  ledger format. Labels in the file: `source: "supa-gen"`, `auto_generated:
  true`, and `timing` as the response really provides it.
- The four failure classes from `transcripts.md`: a failed generate on a video
  is a fact about the video (a miss with detail "supadata generate failed: …");
  network, quota and auth failures are never misses.
- Find every reader of `source` (`grep -rn '"source"' tools/ *.js *.html`; which
  files is `# UNVERIFIED`) and update them, plus `data-model.md` and
  `transcripts.md`. If a reader lives outside the gate scope below, widen the
  scope in this block and say so in the progress Notes.
- Tests in `tools/test_fetch_transcripts.py`, HTTP mocked: unreachable from
  `auto`/`exact`; refuses without `--limit`; the ledger line; the labels; async
  polling; each failure class.
- No paid call except at most one 1-video smoke run (pre-approved, D4).
- Red first: a test-author subagent writes the tests from these bullets.
- Write `.lh/S7.criteria.md`: the brief's step 3 route rules, the four failure
  classes, the never-under-auto rule, honest labels, the ledger.

Proof commands: `cd tools && python3 test_fetch_transcripts.py` → pass; `tools/.venv/bin/python tools/fetch_transcripts.py --help | grep supadata-generate` → present.
Gate:
```
GATE --unit S7 --base <S6 done commit> --red <red commit> \
  --scope "tools/fetch_transcripts.py tools/test_fetch_transcripts.py tools/atu.py tools/query.py tools/excerpt.py tools/build_index.py specs/** docs/** CHANGELOG.md plans/**" \
  --tests "tools/test_fetch_transcripts.py" \
  --fast "cd tools && python3 test_fetch_transcripts.py" --full "<FULL>" --baseline .lh/baseline.txt \
  --review .lh/S7.criteria.md
```
Red first: yes. Review wave: yes (money and labels).
Stop and ask if: the price puts the remaining misses above 300 credits; the docs
contradict the brief (sync vs async, the same API key).

## Session 8: paid run, docs, write-up   (est. 80k, branch `chore/supadata-generate-run`)

/goal Session 8 of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S8` line from the session's gate command run after that commit, row S8 of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message prints the next /goal line (Milestone M3) from the goal file. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets:
- First, red first: add a repeatable `--video ID` filter to
  `fetch_transcripts.py` (only those videos are candidates; an ID not in the
  catalogue is an error, not a silent skip), tests in
  `test_fetch_transcripts.py`. D4's answer: the spend goes only through it.
- Before spending: print D4's 11 Tier 1 videos and the expected cost (622
  credits), then proceed: that spend is approved (D4, 2026-12-10).
- `--probe`, then the pilot: D4's five cheapest, with `--video` and `--limit 5`;
  check the files' labels and the ledger; then the other six in
  `--video`/`--limit` batches up to the 300-credit daily cap.
- Every 2026 miss ends fetched or with a `detail` that is a fact about the
  video; the 41 misses D4 does not buy keep their caption detail.
- `IDEM`, `refresh_docs.py`; update the `docs/STATE.md` state table (speaker and
  transcript coverage, credits this month); add a dated write-up to
  `docs/HISTORY.md`; add `docs/TODO.md` lines for anything left.
- uitest; record the check and skip counts.

Proof commands: `cd tools && python3 test_fetch_transcripts.py` → pass; `IDEM` → exit 0; `cd tools && python3 refresh_report.py` → the 2026 transcript gap equals members-only (18) plus the 41 unbought caption-disabled misses (D4) plus documented generate failures.
Gate:
```
GATE --unit S8 --base <S7 done commit> --red <red commit> \
  --scope "tools/fetch_transcripts.py tools/test_fetch_transcripts.py data/** talks/** docs/** README.md CHANGELOG.md specs/** plans/**" \
  --tests "tools/test_fetch_transcripts.py" \
  --fast "<IDEM> && cd tools && python3 test_fetch_transcripts.py" --full "<FULL>" --baseline .lh/baseline.txt
```
Red first: yes (the `--video` filter, D4 2026-12-10). Review wave: milestone only.
Stop and ask if: the spend would pass 300 credits in a day or touch a video
outside D4's 11 (622 credits in all); more than 20% of
generate calls fail.
Manual QA after this session: check two `supa-gen`
transcripts against their videos.

## Milestone M3: the whole plan   (est. 60k)

/goal Milestone M3 of plans/coverage-speakers-transcripts.goal.md is done: the transcript shows a `GATE PASS unit=M3` line from the milestone's gate line, or a `GATE FAIL` whose repair tasks are written as new rows in plans/coverage-speakers-transcripts.progress.md and committed, and the final message checks the brief's "Done when" list item by item. Or stop after 40 turns.

Criteria: `.lh/M3.criteria.md` = the brief's "Done when", D1-D6, all unit proofs.
Gate: as M1, with `--unit M3`, the union of the S1-S8 scopes plus
`.claude/prompts/**`, and
`--review .lh/M3.criteria.md`.
Also: a final Lessons cleanup;
`python3 ~/.claude/skills/long-horizon/scripts/calibrate.py --retro plans/coverage-speakers-transcripts.progress.md`.

## Session 5b: devoxx, berkeley-agentic-ai-summit (D2 leftovers)   (est. 60k, branch `feat/agenda-devoxx-berkeley`)

Run only after the S1-S8 stack is merged into `main`; branch from `main` (D1).
Before it runs: a bead under `atu-viu` with `metadata.unit = S5b`, and an
`S5b` case in `atu-bd-loop`'s `unit_cfg` (scope, tests and fast as S3).

/goal Session 5b of plans/coverage-speakers-transcripts.goal.md is done, exactly as its bullets specify: the change is committed and the transcript shows a `GATE PASS unit=S5b` line from the session's gate command run after that commit, row S5b of plans/coverage-speakers-transcripts.progress.md is filled in (status, peak, commit, gate tree, proof, manual QA) and committed, and the final message summarises the result. A `GATE FAIL` with `repeat=2` or more means: change the approach or stop and report, do not repeat it. Or stop after 60 turns.

Bullets: as Session 3, for devoxx (cfp.dev `/api/public/talks`, nine 2026
events; titles decorated "… By Speaker" and "[VDBUH2026] Speaker: Title", so
the decorations are stripped only with a checked speaker, as S3-S5 did) and
berkeley-agentic-ai-summit (the Berkeley RDI summit page, inline YouTube ids:
a video id on the page pairs a session with a talk directly, no title match
needed). Re-measure first: on 2026-12-10 (before the merge with `main`) the
2026 speaker gaps were devoxx 30 of 161 and berkeley-agentic-ai-summit 27 of
159; after the merge, re-check D2's ≥25 list (`refresh_report.py`) and add
any new conference to this row or to a written reason.
Proof commands and gate: as Session 3, with `--unit S5b --base <main after the merge>`.
Red first: no. Review wave: milestone only (none left: the maintainer decides
whether S5b gets one).
Stop and ask if: as Session 3.
