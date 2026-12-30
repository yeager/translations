#!/usr/bin/env bash
set -euo pipefail
name="$1"
case "$name" in libx11-dev|libsm-dev|libxrandr-dev|libxtst-dev) ;; *) exit 2 ;; esac
/usr/bin/python3 -u ddtp_malin_model_worker.py --package "$name" --limit 1
for account in axel alma; do
    /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase compare --limit 1
    /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase apply --limit 1
    sleep 15
done
