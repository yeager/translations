#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
package=libkf5completion5
for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_libkf5completion5_ordered_007.py "$account"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
done
