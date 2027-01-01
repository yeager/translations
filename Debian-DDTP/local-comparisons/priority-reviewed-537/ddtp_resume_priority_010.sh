#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
packages=(python3-lazr.restfulclient libqt5texttospeech5 libkpathsea6 libtimedate-perl)
for package in "${packages[@]}"; do
 /usr/bin/python3 -u ddtp_malin_model_worker.py --package "$package" --limit 1
done
for package in "${packages[@]}"; do
 for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_priority_ordered_010.py "$account" "$package"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
 done
done
