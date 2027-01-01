#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
package=libkf5jobwidgets5
for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_jobwidgets_ordered_009.py "$account"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
done
