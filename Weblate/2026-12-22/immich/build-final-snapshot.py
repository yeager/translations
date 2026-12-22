import json
from pathlib import Path
import polib
P=Path(__file__).parent
for component,basename in [('immich','immich'),('glossary','glossary')]:
 units=json.load(open(P/f'{component}-units.json'))
 po=polib.POFile()
 po.metadata={'Project-Id-Version':'Immich','PO-Revision-Date':'2026-12-22 20:00+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for u in units:
  e=polib.POEntry(msgid=u['source'][0],msgstr=u['target'][0],msgctxt=f"{u['context']} [{u['id']} ]",occurrences=[(component,str(u['position']))])
  if u.get('note'): e.comment=u['note']
  po.append(e)
 po.save(P/f'{basename}-current.po')
 (P/f'{basename}-targets.txt').write_text('\n'.join(u['target'][0] for u in units)+'\n')
 stats={'component':component,'units':len(units),'translated':sum(bool(u['translated']) for u in units),'empty':sum(not u['target'] or not u['target'][0].strip() for u in units),'fuzzy':sum(bool(u['fuzzy']) for u in units),'approved':sum(bool(u['approved']) for u in units),'failing_checks':sum(bool(u['has_failing_check']) for u in units),'comments':sum(bool(u['has_comment']) for u in units)}
 (P/f'{basename}-stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
 print(stats)
