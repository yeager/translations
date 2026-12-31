#!/bin/bash
set -u
cd "$1" || exit 1
msgfmt --check --check-format -o /dev/null catalog.po 2>msgfmt.txt
echo $? > msgfmt.status
l10n-lint catalog.po --format json > lint.json
svlang --json check --file text.txt > svlang.json
hunspell -d sv_SE -l < text.txt | sort | uniq -c | sort -nr > hunspell.txt
python3 check-terms.py > terminology.log
python3 check-tm.py > tm.log
