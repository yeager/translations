#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
package=libvirt-daemon-lock
for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_libvirt_lock_ordered_008.py "$account"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
done
