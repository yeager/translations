import json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile('/tmp/peach-dev-latest.po')
en=json.load(open(p.parent/'peach-sv-review/original/dev/en.json'))['common']
rows=[];out=polib.POFile();out.metadata=live.metadata
for key in ['commaSeparator','clauseSeparator']:
 e=next(e for e in live if e.msgctxt=='common.'+key)
 assert en[key] in [', ','; '] and e.msgstr==en[key].strip()
 rows.append(dict(key=e.msgctxt,source=e.msgid,before=e.msgstr,after=en[key]))
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=en[key]))
out.save(str(p/'dev.po'))
(p/'delta.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
