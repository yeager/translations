#!/bin/bash
set -euo pipefail
D="$(dirname "$0")/$1"
N=$(python3 -c "import json;print(sum(not x.get('isHidden') for x in json.load(open('$D/source-rows.json'))))")
cp "$(dirname "$0")/release-dev-bim/check.py" "$D/"
sed -i "s/assert len(po)==116/assert len(po)==$N/" "$D/check.py"
python3 "$D/check.py"
l10n-lint --language sv --format json "$D/reviewed-full-visible.po" > "$D/lint-full.json" || true
python3 -c "import polib; p=polib.pofile('$D/reviewed-delta.po');print('\\n'.join(x.msgstr or ' '.join(x.msgstr_plural.values()) for x in p))" | hunspell -d sv_SE -l > "$D/spelling.txt" || true
