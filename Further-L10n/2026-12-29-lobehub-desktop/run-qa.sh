#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
python3 review.py || exit 1
python3 check-terms.py || exit 1
l10n-lint lint-sv.json --reference lint-en.json --language sv --terminology --format json --output lint.json
svlang --json check --file sv.txt >svlang.json 2>svlang.stderr
svlang --json consistency catalog.po >consistency.json 2>consistency.stderr
hunspell -d sv_SE -l sv.txt | sort -u >hunspell.txt
msgfmt --check -o /dev/null catalog.po 2>msgfmt.txt
