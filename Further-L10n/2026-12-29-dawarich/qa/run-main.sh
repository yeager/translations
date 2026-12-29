#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.."
python3 qa/check-main.py || exit 1
l10n-lint qa/main-lint-sv.json --reference qa/main-lint-en.json --language sv --terminology --format json --output qa/main-lint.json
svlang --json check --file qa/main-sv.txt > qa/main-svlang.json 2>qa/main-svlang.stderr
hunspell -d sv_SE -l qa/main-sv.txt | sort -u > qa/main-hunspell.txt
python3 - <<'PY'
import csv,json,pathlib
p=pathlib.Path('qa')
rows=list(csv.DictReader((p/'main-draft-review.tsv').open(),delimiter='\t'));q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(p/'main-catalog.po').write_text(header+'\n\n'.join('msgctxt '+q(r['key'])+'\nmsgid '+q(r['English'])+'\nmsgstr '+q(r['Swedish draft']) for r in rows)+'\n')
PY
msgfmt --check -o /dev/null qa/main-catalog.po 2>qa/main-msgfmt.txt
svlang --json consistency qa/main-catalog.po > qa/main-consistency.json 2>qa/main-consistency.stderr
