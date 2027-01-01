#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:?lane required}" in
  1) packages=(gir1.2-gnomedesktop-3.0 python3-argcomplete python3-setproctitle);;
  2) packages=(libpkcs11-helper1t64 netavark plasma-desktop-data);;
  3) packages=(libslirp0 python3-numpy-dev python3-zope.interface);;
  *) exit 2;;
esac
for package in "${packages[@]}"; do
 /usr/bin/python3 -u ddtp_malin_model_worker.py --package "$package" --limit 1
done
for package in "${packages[@]}"; do
 for account in axel alma; do
  /usr/bin/python3 -u ddtp_record_priority_ordered_013.py "$account" "$package"
  /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --phase apply --package "$package" --limit 1
 done
done
