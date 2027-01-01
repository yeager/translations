#!/bin/bash
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
status=$(/usr/bin/python3 - "$dir/state.json" <<'PYGUARD'
import json, sys
from pathlib import Path
print(json.loads(Path(sys.argv[1]).read_text()).get("status", ""))
PYGUARD
)
if [ "$status" != "verified" ]; then
  echo "F-Droid Swedish uploads are still pending."
  exit 0
fi
bash "$HOME/.cache/archive-l10n-review.sh" "$dir" "Svenska/fdroid-weblate-po-upload-20270101" "Archive verified F-Droid Swedish PO uploads"
systemctl --user disable --now fdroid-sv-po-upload.timer
