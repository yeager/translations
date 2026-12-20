#!/bin/bash
set -euo pipefail
D="$(realpath "$(dirname "$0")/$1")"
R="$(realpath "$(dirname "$0")/../../20261218/github-archive-repo")"
N="$(basename "$D")"
cp -a "$D" "$R/Crowdin/OpenProject/2026-12-20/"
git -C "$R" add "Crowdin/OpenProject/2026-12-20/$N"
git -C "$R" diff --cached --check
gitleaks git --staged --redact --exit-code 1 "$R" >/dev/null 2>&1
git -C "$R" commit -qm "Archive OpenProject $N Swedish review"
git -C "$R" pull --rebase -q origin main
for attempt in 1 2 3 4 5; do
  if git -C "$R" push -q origin main; then break; fi
  git -C "$R" pull --rebase -q origin main
  if [ "$attempt" = 5 ]; then exit 1; fi
done
git -C "$R" log -1 --format=%h
