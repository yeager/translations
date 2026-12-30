#!/usr/bin/env bash
set -u
cd "$(dirname "$0")" || exit 1
for name in wtype libaquamarine15 firefox-esr-l10n-lv nsd python3-findpython r-cran-pander r-cran-psychotools fonts-gfs-theokritos; do
    ready=0
    for attempt in $(seq 1 288); do
        if /usr/bin/python3 - "$name" <<'PY'
import json,sys
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
name=sys.argv[1]
rows=json.loads(Path('DDTP-archive-yeager-reviewed-783.json').read_text())
row=next(r for r in rows if r['package']==name)
path=Path('DDTP-archive-yeager-submissions.jsonl')
if not path.exists():sys.exit(1)
receipts=[json.loads(s) for s in path.read_text().splitlines() if s.strip()]
sys.exit(0 if any(r.get('package')==name and r.get('status')=='saved_verified'
    and r.get('source_sha256')==row['source_sha256']
    and r.get('candidate_sha256')==candidate_sha(row) for r in receipts) else 1)
PY
        then ready=1; break; fi
        sleep 300
    done
    if [ "$ready" -eq 0 ]; then echo "$name awaiting verified submission"; continue; fi
    echo "Reviewing $name"
    /usr/bin/python3 -u ddtp_malin_model_worker.py --package "$name" --limit 1 || continue
    for account in axel alma; do
        /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase compare --limit 1 || break
        /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase apply --limit 1 || break
        sleep 15
    done
    sleep 15
done
