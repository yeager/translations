#!/bin/bash
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
bash "$HOME/.cache/archive-l10n-review.sh" "$dir" "Svenska/f-droid-repomaker-sv-20270102" "Archive verified Repo Maker Swedish translations"
systemctl --user disable --now fdroid-repomaker-sv-upload.timer
