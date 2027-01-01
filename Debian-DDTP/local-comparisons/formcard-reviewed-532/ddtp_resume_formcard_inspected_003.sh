#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
package=qml6-module-org-kde-kirigamiaddons-formcard
for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_formcard_ordered_003.py "$account"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
done
