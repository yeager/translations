#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
python3 check.py
mkdir -p qa
python3 - <<'PY'
import csv,json
rows=list(csv.DictReader(open('source-target.tsv'),delimiter='\t'))
for lang in ['English','Swedish']:
 json.dump({r['key']:r[lang] for r in rows},open('qa/'+lang+'.json','w'),ensure_ascii=False)
open('qa/sv.txt','w').write('\n'.join(r['Swedish'] for r in rows)+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
open('qa/catalog.po','w').write(header+'\n\n'.join('msgctxt '+q(r['key'])+'\nmsgid '+q(r['English'])+'\nmsgstr '+q(r['Swedish']) for r in rows)+'\n')
PY
l10n-lint qa/Swedish.json --reference qa/English.json --language sv --terminology --format json --output qa/lint.json
svlang --json check --file qa/sv.txt >qa/svlang.json 2>qa/svlang.stderr
svlang --json consistency qa/catalog.po >qa/consistency.json 2>qa/consistency.stderr
hunspell -d sv_SE -l qa/sv.txt | sort -u >qa/hunspell.txt
msgfmt --check -o /dev/null qa/catalog.po 2>qa/msgfmt.txt
