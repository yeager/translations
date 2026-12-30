#!/usr/bin/env bash
set -u
cd "$(dirname "$0")" || exit 1
for name in ibus-gtk3 libedataserverui4-1.0-0t64 xfce4-power-manager-data network-manager-applet; do
    echo "Reviewing $name"
    python3 -u ddtp_malin_model_worker.py --package "$name" --limit 1 || continue
    for account in axel alma; do
        python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase compare --limit 1 || break
        python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase apply --limit 1 || break
        sleep 15
    done
    sleep 15
done
