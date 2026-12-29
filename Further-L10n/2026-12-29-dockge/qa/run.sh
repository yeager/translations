#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.."
python3 qa/check.py || exit 1
python3 - <<'PY'
import json,pathlib
p=pathlib.Path('.')
for lang,path in [('en','upstream/frontend/src/lang/en.json'),('sv','proposed/frontend/src/lang/sv-SE.json')]:
 (p/'qa'/('lint-'+lang+'.json')).write_text(json.dumps(json.loads((p/path).read_text()),ensure_ascii=False,indent=2)+'\n')
PY
l10n-lint qa/lint-sv.json --reference qa/lint-en.json --language sv --terminology --format json --output qa/lint.json
svlang --json check --file qa/sv.txt > qa/svlang.json 2>qa/svlang.stderr
svlang --json consistency qa/catalog.po > qa/consistency.json 2>qa/consistency.stderr
hunspell -d sv_SE -l qa/sv.txt | sort -u > qa/hunspell.txt
msgfmt --check -o /dev/null qa/catalog.po 2>qa/msgfmt.txt
