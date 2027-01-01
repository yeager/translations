#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for account in axel alma; do
  for phase in compare apply; do
    /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase "$phase" --package libportal1 --limit 1
  done
done
