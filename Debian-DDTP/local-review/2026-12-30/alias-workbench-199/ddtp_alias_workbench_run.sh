#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
exec /usr/bin/python3 -u ddtp_alias_workbench.py --output "$PWD/DDTP-review-workbench-alias-$(date -u +%Y%m%dT%H%M%SZ).json" --limit 12 --attempts 24
