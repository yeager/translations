#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 build.py
python3 verify.py
python3 make-qa.py
msgfmt --check --check-format -o /dev/null catalog.po > gettext.log 2>&1
l10n-lint --language sv --format json --output lint.json catalog.po > lint.log 2>&1 || true
python3 -c 'import json; assert json.load(open("lint.json"))["errors"]==0'
svlang --json consistency catalog.po > consistency.json 2> consistency.log || true
cat R-text.txt QML-text.txt > text.txt
for mode in check skrivregler svengelska; do
 svlang --json "$mode" --file text.txt > "svlang-$mode.json" 2> "svlang-$mode.log" || true
done
hunspell -d sv_SE -l < text.txt | sort | uniq -c | sort -nr > hunspell.txt
python3 check-terms.py
python3 check-tm.py
python3 r-lookup.py > R-lookup-results.txt 2>&1
python3 qt-lookup.py > Qt-lookup-results.txt 2>&1
gitleaks dir --redact --no-banner --report-format json --report-path gitleaks.json . > gitleaks.log 2>&1
