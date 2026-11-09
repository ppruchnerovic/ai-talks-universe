# Progress: close the speaker and transcript gaps for 2026

Goal file: `.claude/prompts/coverage-speakers-transcripts.goal.md`
Plan base: `791d0ed37`
Branch policy: one branch and PR per session (D1). Branch from `main` if the
previous PR is merged, else stack on the previous branch and open the PR
against it. Never merge your own PR. Milestones run on the latest session branch.
Lessons (read at the start of every attempt; at most about 20; cleaned up at milestones):
- Video ids can start with `_`: never filter `data/transcripts/` by a leading underscore, exclude `_misses.json` by name (S1 first counted 144 gaps instead of 77).
- The commit hook reads the whole Bash command: keep heredocs out of a command that runs `git commit`, use `-F <file>`.
- `query.py --stats` counts indexed transcripts (4,052 for 2026), the coverage table counts files (4,056); do not mix them in a before/after.

| # | Unit | Status | Est. | Peak | Rung | Commit | Gate | Proof result | Review | Manual QA open | Notes |
|---|------|--------|------|------|------|--------|------|--------------|--------|----------------|-------|
| S1 | Coverage report in refresh_report.py + refresh_local.sh | done | 95k | ~105k (estimate, no meter) | 1 (first attempt) | `3745a7e24` (red: `82b36ebf7`) | PASS, tree `397890385e26` | `refresh_report.py -o` twice, `cmp` silent, rc 0; table in `/tmp/r1.md`: 35 conferences, 4,133 talks, 1,580 no speakers, 77 no transcript = 59 miss + 18 members-only + 0 pending. `test_refresh_report.py` 52 checks | milestone only | refresh PR body shows the table (needs the timer; the next refresh from `main` only shows it after this branch is merged) | Baseline `FULL` green, `.lh/baseline.txt` empty; per suite: excerpt 57, fetch_transcripts 161, infoq 54, query 75, semantic 60, speakers 18, stem 5, topics 509. uitest (baseline for M1, nothing in data or UI changed): 227 checks, 0 failing, 1 skipped. members-only = detail contains "requires channel membership" (the 18 goto misses); the two other 403 details stay `miss`: usenix-security `T1DtBdls18o` "age-restricted and requires authentication" (2026) and nvidia-gtc `8v-EVF8u4OQ` "age-restricted or members-only" (not in talks.json). S8 should decide whether to spend on the age-restricted one. Body wiring confirmed by reading: `-o "$REPORT"` then `gh pr create/edit --body-file "$REPORT"`; rc still comes from the field table only. Not done, outside the gate scope: `.github/PULL_REQUEST_TEMPLATE.md` still lists eight suites (publishing.md asks to change it with the chain); add it to a later scope. A tool outside this session appended `.bv/` to `.gitignore` mid-run; reverted, it is already in `.git/info/exclude`. |
| S2 | Seed check, qcon-infoq, site research, agenda.py, the-ai-conference | todo | 110k | | | | | | | spot-check 10 matches | |
| M1 | Milestone: S1-S2 | todo | 60k | | | | | | | | |
| S3 | ai-devcon-tessl, ai-council, ray-summit | todo | 100k | | | | | | | | |
| S4 | black-hat, Sched (kubecon, lf-ai-dev, mcp-dev-summit) | todo | 100k | | | | | | | | |
| S5 | code-with-claude, mlops-world-tmls, owasp-genai, ai-dev-deeplearning, pydata, rest | todo | 110k | | | | | | | | |
| M2 | Milestone: S3-S5 (speaker phase) | todo | 60k | | | | | | | | |
| S6 | Retry misses, official-site transcript routes | todo | 70k | | | | | | | | |
| S7 | `--source supadata-generate` route | todo | 100k | | | | | | | | |
| S8 | Paid run, STATE/HISTORY/TODO | todo | 80k | | | | | | | check 2 transcripts | |
| M3 | Milestone: whole plan vs "Done when" | todo | 60k | | | | | | | | |
