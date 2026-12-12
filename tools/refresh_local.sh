#!/usr/bin/env bash
# The whole refresh, on the machine that has the keys.
#
#     tools/refresh_local.sh                 # refresh, fetch up to 300 transcripts, push a PR
#     tools/refresh_local.sh --limit 50      # spend at most 50 Supadata credits
#     tools/refresh_local.sh --no-transcripts
#     tools/refresh_local.sh --monthly-budget 2000   # override SUPADATA_MONTHLY_BUDGET
#     tools/refresh_local.sh --no-update     # do not upgrade yt-dlp first
#     tools/refresh_local.sh --dry-run       # print the plan, touch nothing
#
# Why this exists: the GitHub Actions refresh could enumerate but never
# enrich (no key in the repo's secrets) and by design never fetched
# transcripts (YouTube meters captions per IP and blocks cloud ranges). Both
# keys live on this machine, so this is where the chain runs, daily, from the
# systemd timer in tools/systemd/ (see install_refresh_timer.sh).
#
# Keys are read from $ATU_ENV_FILE, default ~/.config/ai-talks-universe/env,
# a `KEY=value` file with mode 600 that a timer can read and a shell profile
# never is:
#
#     YOUTUBE_API_KEY=...       descriptions and dates (free tier)
#     SUPADATA_API_KEY=...      transcripts from any network (credits)
#     GH_TOKEN=...              for gh and the push; a timer inherits no shell auth
#     SUPADATA_MONTHLY_BUDGET=3000   credits per calendar month (default 3000, the Pro plan)
#
# Credits are metered in ~/.config/ai-talks-universe/credits-YYYY-MM.log, one
# "date attempted" line per run, where attempted = fetched + missed + LEFT
# TransientError (Supadata charges for a miss too, and may have charged for a
# transient answer; a language re-request costs a second credit the
# ledger does not see, so leave a little headroom). Before fetching, --limit is
# lowered to what is left of the month; at zero the fetch is skipped and the
# rest of the refresh still runs.
#
# What it does, and where it stops:
#
#   1. refuses a dirty tree, a second concurrent run, a missing key, no ruff,
#      no gh login for github.com, or an open pull request from an earlier refresh-* branch (its
#      transcripts live only on that branch; merge or close it first or the
#      same videos are bought again)
#   2. upgrades yt-dlp in tools/.venv (YouTube changes, enumeration follows),
#      then check_registry.py
#   3. sync_catalog.py --refresh, enrich.py for this year, sync_catalog.py
#   4. fetch_transcripts.py --source supadata for this year, capped by --limit
#      and by the monthly budget; records the credits in the ledger
#   5. sync_catalog.py, build_index.py, refresh_docs.py (the counts in
#      README.md, docs/GUIDE.md and docs/STATE.md)
#   6. refresh_report.py — exit 2 (a field lost coverage, the throttled-
#      enumeration signature) aborts the run and resets the tree. The same
#      report ends with the per-conference coverage table for this year's
#      talks (no speakers, no transcript and why); that part only informs
#   7. tools/verify.py, the checks CI runs (every tools/test_*.py by glob)
#   8. commit to refresh-YYYY-MM-DD, push, open a pull request with the
#      report as its body; commit and PR title are
#      "chore(refresh): refresh the catalogue YYYY-MM-DD". Merging is the human gate; it triggers pages.yml.
#
# A run that changes nothing exits 0 with no commit. Everything is logged to
# logs/refresh-YYYY-MM-DD.log (gitignored); the last lines are the summary.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLS="$ROOT/tools"
PY="$TOOLS/.venv/bin/python"; [ -x "$PY" ] || PY=python3
LIMIT=300
TRANSCRIPTS=1
UPDATE=1
DRY=0
MONTHLY_BUDGET=""
ENV_FILE="${ATU_ENV_FILE:-$HOME/.config/ai-talks-universe/env}"
LEDGER="$(dirname "$ENV_FILE")/credits-$(date +%Y-%m).log"
YEAR="$(date +%Y)"
TODAY="$(date +%F)"
BRANCH="refresh-$TODAY"
LOCK="$ROOT/logs/refresh.lock"
LOG="$ROOT/logs/refresh-$TODAY.log"
REPORT="$ROOT/logs/refresh-$TODAY-report.md"
FETCH_OUT="$ROOT/logs/refresh-$TODAY-fetch.txt"

while [ $# -gt 0 ]; do
  case "$1" in
    --limit) LIMIT="$2"; shift 2 ;;
    --no-transcripts) TRANSCRIPTS=0; shift ;;
    --monthly-budget) MONTHLY_BUDGET="$2"; shift 2 ;;
    --no-update) UPDATE=0; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) sed -n '2,40p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

mkdir -p "$ROOT/logs"
exec > >(tee -a "$LOG") 2>&1
echo "== refresh_local.sh $TODAY (limit $LIMIT, transcripts $TRANSCRIPTS, dry-run $DRY)"

run() {                       # print, then run unless --dry-run
  echo "+ $*"
  [ "$DRY" = 1 ] || "$@"
}

# ---- 1. preconditions ------------------------------------------------------
if [ -f "$ENV_FILE" ]; then
  set -a; . "$ENV_FILE"; set +a
fi
if [ -z "${YOUTUBE_API_KEY:-}" ]; then
  echo "YOUTUBE_API_KEY is not set (looked in $ENV_FILE). Without it enrich.py"
  echo "falls back to a yt-dlp extraction per video, hours long and IP-hostile." >&2
  exit 2
fi
if [ "$TRANSCRIPTS" = 1 ] && [ -z "${SUPADATA_API_KEY:-}" ]; then
  echo "SUPADATA_API_KEY is not set (looked in $ENV_FILE); pass --no-transcripts to skip." >&2
  exit 2
fi
MONTHLY_BUDGET="${MONTHLY_BUDGET:-${SUPADATA_MONTHLY_BUDGET:-3000}}"
command -v gh >/dev/null || { echo "gh (GitHub CLI) is required to open the pull request" >&2; exit 2; }
# Scoped to github.com: with GH_TOKEN and a keyring login side by side, an
# unscoped `gh auth status` failed on the other entry and stopped the run.
gh auth status --hostname github.com >/dev/null 2>&1 || { echo "gh is not authenticated; put GH_TOKEN in $ENV_FILE" >&2; exit 2; }
# The venv's yt-dlp (kept current below) goes first; sync_catalog.py takes it from PATH.
[ -x "$TOOLS/.venv/bin/yt-dlp" ] && export PATH="$TOOLS/.venv/bin:$PATH"
command -v yt-dlp >/dev/null || { echo "yt-dlp must be on PATH for enumeration" >&2; exit 2; }
# verify.py lints in step 7; find out now, before any credit is spent, not after.
command -v ruff >/dev/null || { echo "ruff must be on PATH for verify.py (pip install ruff)" >&2; exit 2; }

cd "$ROOT"
# Untracked transcripts are allowed: an aborted run leaves the ones it bought
# in place (see abort), and the next run folds them in.
dirty="$(git status --porcelain | grep -v '^?? data/transcripts/' || true)"
if [ -n "$dirty" ]; then
  echo "working tree is dirty; commit or stash first:" >&2; echo "$dirty" | head >&2
  [ "$DRY" = 1 ] || exit 2
fi
if [ "$(git rev-parse --abbrev-ref HEAD)" != "main" ]; then
  echo "not on main (on $(git rev-parse --abbrev-ref HEAD))" >&2
  [ "$DRY" = 1 ] || exit 2
fi
stale_prs="$(gh pr list --state open --json headRefName -q '.[].headRefName' 2>/dev/null \
             | grep '^refresh-' | grep -vx "$BRANCH" || true)"
if [ -n "$stale_prs" ]; then
  echo "an earlier refresh is still open; merge or close it first, its transcripts live only there:" >&2
  echo "$stale_prs" >&2
  [ "$DRY" = 1 ] || exit 2
fi
if [ "$DRY" = 0 ]; then
  exec 9>"$LOCK"
  flock -n 9 || { echo "another refresh is running (lock $LOCK)" >&2; exit 2; }
fi

# ---- reset on any failure after this point ---------------------------------
abort() {
  echo "!! aborted at: $1"
  if [ "$DRY" = 0 ]; then
    # Tracked files go back to main. Untracked files are removed, except new
    # transcripts: those cost credits, they are good whatever went wrong
    # upstream, and the next run's sync_catalog.py folds them in.
    git checkout -q -- .
    git clean -qfd -e 'data/transcripts/*' data talks
    git checkout -q main 2>/dev/null || true
  fi
  echo "== FAILED $TODAY — tree reset, see $LOG"
  exit 1
}

run git pull --ff-only origin main || abort "git pull"

# ---- 2–3. yt-dlp, registry, enumerate, enrich, derive -----------------------
cd "$TOOLS"
if [ "$UPDATE" = 1 ] && [ -x "$TOOLS/.venv/bin/pip" ]; then
  # Best effort: a PyPI outage must not cost the day's refresh.
  run "$TOOLS/.venv/bin/pip" install -q -U yt-dlp || echo "!! yt-dlp upgrade failed, continuing with $(yt-dlp --version)"
fi
echo "+ yt-dlp $(yt-dlp --version)"
run python3 check_registry.py || abort "check_registry.py"
run python3 sync_catalog.py --refresh || abort "sync_catalog.py --refresh"
run python3 enrich.py --min-year "$YEAR" --include-unknown-year || abort "enrich.py"
run python3 sync_catalog.py || abort "sync_catalog.py after enrich"

# ---- 4. transcripts, capped -------------------------------------------------
# The route is forced, so no --probe: the probe exists to choose a route and
# would cost a credit a day for nothing. A miss is bookkeeping, not failure —
# the fetcher records it in _misses.json and exits 0.
if [ "$TRANSCRIPTS" = 1 ]; then
  spent=0; [ -f "$LEDGER" ] && spent="$(awk '{s+=$2} END{print s+0}' "$LEDGER")"
  left=$(( MONTHLY_BUDGET - spent ))
  echo "+ credits: $spent of $MONTHLY_BUDGET spent this month ($LEDGER), $left left"
  if [ "$left" -le 0 ]; then
    echo "!! monthly budget exhausted; skipping transcripts this run"
    TRANSCRIPTS=0
  elif [ "$left" -lt "$LIMIT" ]; then
    echo "+ lowering --limit $LIMIT to $left, the rest of the month's budget"
    LIMIT="$left"
  fi
fi
if [ "$TRANSCRIPTS" = 1 ]; then
  run "$PY" fetch_transcripts.py --source supadata --min-year "$YEAR" \
      --include-unknown-year --workers 32 --limit "$LIMIT" 2>&1 | tee "$FETCH_OUT" \
      || abort "fetch_transcripts.py"
  if [ "$DRY" = 0 ]; then
    attempted="$(grep -oE '^done: [0-9]+ fetched, [0-9]+ missed' "$FETCH_OUT" | awk '{print $2+$4}' || true)"
    # A LEFT TransientError may already have been charged (a 200 or completed
    # job without content, unreadable timings, a jobless 202, a vanished or
    # stalled job), yet it is in neither "fetched" nor "missed". Count it, so
    # the budget errs high; RateLimited (a 429) is not charged and is left out.
    left_n="$(grep -cE '^\[[0-9]+/[0-9]+\] LEFT TransientError ' "$FETCH_OUT" || true)"
    attempted=$(( ${attempted:-0} + ${left_n:-0} ))
    mkdir -p "$(dirname "$LEDGER")"
    echo "$TODAY $attempted" >> "$LEDGER"
    echo "+ credits: $attempted attempted this run (${left_n:-0} of them LEFT), recorded in $LEDGER"
  fi
fi

# ---- 5. derive and index ----------------------------------------------------
run python3 sync_catalog.py || abort "sync_catalog.py after fetch"
run python3 build_index.py || abort "build_index.py"
run python3 refresh_docs.py || abort "refresh_docs.py"

cd "$ROOT"
if [ "$DRY" = 0 ] && [ -z "$(git status --porcelain)" ]; then
  echo "== nothing changed on $TODAY"; exit 0
fi

# ---- 6. the coverage gate ---------------------------------------------------
# One file, two tables: the field table decides rc, the per-conference gap
# table below it (speakers, transcripts by reason) never does. $REPORT is the
# pull request body in step 8, so both reach the reviewer.
cd "$TOOLS"
set +e
run python3 refresh_report.py -o "$REPORT"; rc=$?
set -e
[ "$DRY" = 1 ] && rc=0
case "$rc" in
  0) ;;
  2) echo "!! a field lost more coverage than the tolerance allows — the throttled-enumeration"
     echo "   signature. Report kept at $REPORT; nothing committed."
     abort "refresh_report.py (regression)" ;;
  *) abort "refresh_report.py (exit $rc)" ;;
esac

# ---- 7. verify --------------------------------------------------------------
# The same checks as CI (lint, registry, doc map, every test_*.py by glob, the
# doc numbers). Its rebuild step skips itself: the tree is dirty by now.
run python3 verify.py || abort "verify.py"

# ---- 8. branch, push, pull request ------------------------------------------
cd "$ROOT"
stats=""
[ "$DRY" = 1 ] || stats="$(python3 tools/query.py --stats 2>/dev/null | head -3 | tr '\n' ' ' || true)"
run git checkout -q -B "$BRANCH" || abort "git checkout"
run git add -A || abort "git add"
run git commit -q -m "chore(refresh): refresh the catalogue $TODAY" -m "$stats" || abort "git commit"
run git push -f -u origin "$BRANCH" || abort "git push"
if [ "$DRY" = 0 ]; then
  if gh pr view "$BRANCH" >/dev/null 2>&1; then
    gh pr edit "$BRANCH" --body-file "$REPORT" >/dev/null
  else
    gh pr create --base main --head "$BRANCH" \
      --title "chore(refresh): refresh the catalogue $TODAY" --body-file "$REPORT" >/dev/null
  fi
  url="$(gh pr view "$BRANCH" --json url -q .url)"
  git checkout -q main
  echo "== DONE $TODAY — $url"
  echo "$stats"
else
  echo "== dry run complete; would open a pull request from $BRANCH"
fi
