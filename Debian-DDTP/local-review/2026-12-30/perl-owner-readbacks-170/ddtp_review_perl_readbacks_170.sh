#!/usr/bin/env bash
set -u
cd "$(dirname "$0")" || exit 1
for name in libclass-accessor-grouped-perl libfile-next-perl libclass-c3-componentised-perl libtext-csv-xs-perl libcontext-preserve-perl libclass-accessor-chained-perl libstream-buffered-perl liblingua-en-inflect-perl; do
    echo "Reviewing $name"
    /usr/bin/python3 -u ddtp_malin_model_worker.py --package "$name" --limit 1 || { sleep 15; continue; }
    for account in axel alma; do
        /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase compare --limit 1 || break
        /usr/bin/python3 -u ddtp_ordered_model_worker.py --account "$account" --package "$name" --phase apply --limit 1 || break
        sleep 15
    done
    sleep 15
done
