#!/bin/bash
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
bash "$HOME/.cache/archive-l10n-review.sh" "$dir" "Svenska/fdroid-weblate-po-upload-20270101" "Archive verified F-Droid Swedish PO uploads"
systemctl --user disable --now fdroid-sv-po-upload.timer
