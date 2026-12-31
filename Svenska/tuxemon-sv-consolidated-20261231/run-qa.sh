#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 verify-source.py
python3 check-terminology.py
python3 check-duplicate-text.py
python3 make-context-qa.py
python3 test-delivery.py "$HOME/.cache/tuxemon-runtime-sv-20261231"
python3 - <<'PY'
import polib,pathlib
p=polib.pofile('catalog.po');pathlib.Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
PY
(
 cd context-qa
 msgfmt --check --check-format -o /dev/null catalog.po > gettext.log 2>&1
 l10n-lint --language sv --format json --output lint.json catalog.po > lint.log 2>&1 || true
 python3 -c 'import json; assert json.load(open("lint.json"))["errors"] == 0'
 python3 check-terms.py
 python3 check-tm.py
)
svlang --json consistency catalog.po > consistency.json 2> consistency.log
for mode in check skrivregler svengelska; do
 svlang --json "$mode" --file text.txt > "svlang-$mode.json" 2> "svlang-$mode.log" || true
done
hunspell -d sv_SE -l < text.txt | sort | uniq -c | sort -nr > hunspell.txt
gitleaks dir --redact --no-banner --report-format json --report-path gitleaks.json . > gitleaks.log 2>&1
