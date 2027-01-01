#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_noto_ordered_001.py "$account"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package fonts-noto-core --limit 1
done
