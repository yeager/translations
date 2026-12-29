#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.."
python3 qa/check.py || exit 1
for area in web mobile; do
  l10n-lint "qa/lint-${area}-sv.json" --reference "qa/lint-${area}-en.json" --language sv --terminology --format json --output "qa/lint-${area}.json"
done
svlang --json check --file qa/sv.txt > qa/svlang.json 2>qa/svlang.stderr
svlang --json consistency qa/catalog.po > qa/consistency.json 2>qa/consistency.stderr
hunspell -d sv_SE -l qa/sv.txt | sort -u > qa/hunspell.txt
msgfmt --check -o /dev/null qa/catalog.po 2>qa/msgfmt.txt
