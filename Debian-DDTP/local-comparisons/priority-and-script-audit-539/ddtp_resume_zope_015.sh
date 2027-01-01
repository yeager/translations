#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

for account in axel alma; do
 /usr/bin/python3 -u ddtp_record_zope_ordered_015.py "$account" python3-zope.interface
 /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package python3-zope.interface --limit 1
done
