#!/bin/sh
# One harvest without a hand, for cron or any scheduler. Run it in a clone that is used for nothing else.
# Needs READER, READER_MODEL, CRITIC, CRITIC_MODEL in the environment. PUSH_TO=main publishes directly;
# without it a branch is pushed and somebody opens the pull request.
set -eu
cd "$(dirname "$0")/.."
if [ -n "$(git status --porcelain)" ]; then
  # On the branch that only this script uses, this is what an interrupted run left behind. Elsewhere it may be somebody's work.
  [ "$(git branch --show-current)" = harvest ] || { echo "there are changes here; clean up first" >&2; exit 1; }
  git reset -q --hard
  git clean -qfd knowledge record
fi
git fetch -q origin main
git switch -q -C harvest origin/main
python3 tools/crowd.py harvest --forks --issues \
  --reader "$READER" --reader-model "$READER_MODEL" --critic "$CRITIC" --critic-model "$CRITIC_MODEL"
python3 tools/crowd.py validate
git add knowledge record
[ -z "$(git diff --cached --name-only --no-renames --diff-filter=MDT -- knowledge/claims record/legacy_ids.tsv record/findings record/checks record/decisions record/harvests)" ] || { echo "something old was changed" >&2; exit 1; }
if git diff --cached --quiet; then
  echo "nothing new"
else
  git commit -q -m "Harvest $(date -u +%F)"
  git push -q origin "HEAD:${PUSH_TO:-harvest/$(date -u +%F-%H%M)}"
fi
# What reader and critic said, on a branch of its own without history, so that a steward can decide from any computer.
if ls .harvest/answers/*.json > /dev/null 2>&1; then
  rm -f .harvest/index
  GIT_INDEX_FILE=.harvest/index git add -f .harvest/answers
  tree=$(GIT_INDEX_FILE=.harvest/index git write-tree)
  git push -q -f origin "$(git commit-tree "$tree" -m "Answers that may wait for a steward"):refs/heads/answers"
fi
