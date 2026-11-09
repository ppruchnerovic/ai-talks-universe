# Progress: close the speaker and transcript gaps for 2026

Goal file: `.claude/prompts/coverage-speakers-transcripts.goal.md`
Plan base: `791d0ed37`
Branch policy: one branch and PR per session (D1). Branch from `main` if the
previous PR is merged, else stack on the previous branch and open the PR
against it. Never merge your own PR. Milestones run on the latest session branch.
Lessons (read at the start of every attempt; at most about 20; cleaned up at milestones):
- (none yet)

| # | Unit | Status | Est. | Peak | Rung | Commit | Gate | Proof result | Review | Manual QA open | Notes |
|---|------|--------|------|------|------|--------|------|--------------|--------|----------------|-------|
| S1 | Coverage report in refresh_report.py + refresh_local.sh | todo | 95k | | | | | | | refresh PR body shows the table | branch `feat/coverage-report` holds the plan commit |
| S2 | Seed check, qcon-infoq, site research, agenda.py, the-ai-conference | todo | 110k | | | | | | | spot-check 10 matches | |
| M1 | Milestone: S1-S2 | todo | 60k | | | | | | | | |
| S3 | ai-devcon-tessl, ai-council, ray-summit | todo | 100k | | | | | | | | |
| S4 | black-hat, Sched (kubecon, lf-ai-dev, mcp-dev-summit) | todo | 100k | | | | | | | | |
| S5 | code-with-claude, mlops-world-tmls, owasp-genai, ai-dev-deeplearning, pydata, rest | todo | 110k | | | | | | | | |
| M2 | Milestone: S3-S5 (speaker phase) | todo | 60k | | | | | | | | |
| S6 | Retry misses, official-site transcript routes | todo | 70k | | | | | | | | |
| S7 | `--source supadata-generate` route | todo | 100k | | | | | | | approve 1-video smoke run (D4) | |
| S8 | Paid run, STATE/HISTORY/TODO | todo | 80k | | | | | | | approve spend; check 2 transcripts | |
| M3 | Milestone: whole plan vs "Done when" | todo | 60k | | | | | | | | |
