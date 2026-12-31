import json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
live=p.parent/'peach-live-validation-20261231'
rows=[]
for f in sorted((live/'qa').glob('*.po')):
 c=f.stem
 raw={e.msgctxt:e for e in polib.pofile(str(live/'inputs'/(c+'.po'))) if e.msgctxt}
 for q in polib.pofile(str(f)):
  key=q.msgctxt[len(c)+1:];a,b=q.msgid,q.msgstr
  if not (a!=b and a.strip()==b.strip() and a.strip() and (a.startswith(' ') or a.endswith(' '))):continue
  e=raw[key]
  if e.fuzzy or e.msgid_plural:continue
  rows.append(dict(component=c,key=key,source_zh=e.msgid,source_en=a,expected_sv=b,proposed_sv=a))
(p/'manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Project-Id-Version':'Peach'}
for r in rows:q.append(polib.POEntry(msgctxt=r['component']+'.'+r['key'],msgid=r['source_en'],msgstr=r['proposed_sv']))
q.save(str(p/'catalog.po'));(p/'text.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
print('Fragments:',len(rows))
