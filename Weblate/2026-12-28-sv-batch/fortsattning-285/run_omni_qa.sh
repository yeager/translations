#!/bin/bash
set -euo pipefail
n="$1"
for f in prepare_omni_index qa_omni_index upload_omni_index; do sed "s/omniget-index-12/omniget-index-$n/g" "$f"_12.py > "$f"_"$n".py; done
python3 normalize_omni_prepare.py "$n"
python3 prepare_omni_index_"$n".py
python3 qa_omni_index_"$n".py
l10n-lint --format json "omniget-index-$n-qa.po" > "omniget-index-$n-lint.json" || true
msgfmt --check -o /dev/null "omniget-index-$n-qa.po" 2> "omniget-index-$n-msgfmt.txt"
python3 - "$n" <<'PY'
import polib,re,json,sys
n=sys.argv[1];p=polib.pofile(f'omniget-index-{n}-qa.po')
for e in p:
 a=lambda s:sorted(re.findall(r'\{\{[^{}]+\}\}|(?<!\{)\{[^{}]+\}(?!\})|%\(\w+\)s',s))
 assert a(e.msgid)==a(e.msgstr),(e.msgid,e.msgstr)
j=json.load(open(f'omniget-index-{n}-lint.json'));print(len(p),j['errors'],j['warnings']);assert not j['errors']
PY
