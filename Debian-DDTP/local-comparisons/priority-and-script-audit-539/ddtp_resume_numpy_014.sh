#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
/usr/bin/python3 -u ddtp_malin_model_worker.py --package python3-numpy-dev --limit 1
for account in axel alma; do
 /usr/bin/python3 -u ddtp_record_priority_ordered_014.py "$account" python3-numpy-dev
 /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package python3-numpy-dev --limit 1
done
