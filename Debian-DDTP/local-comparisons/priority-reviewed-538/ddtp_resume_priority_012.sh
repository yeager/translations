#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:?lane required}" in
  1) packages=(libkf5auth-data libspectre1 libtcl8.6 gnome-calculator);;
  2) packages=(kinfocenter plasma-workspace-data zenity-common libspelling-common);;
  *) exit 2;;
esac
for package in "${packages[@]}"; do
 /usr/bin/python3 -u ddtp_malin_model_worker.py --package "$package" --limit 1
done
for package in "${packages[@]}"; do
 for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_priority_ordered_012.py "$account" "$package"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
 done
done
