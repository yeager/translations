import json,polib
from pathlib import Path
r=Path(__file__).parent
changes={'hypha-hypha-core':{'delete':'radera','anonymize':'anonymisera'},'pypa-warehouse':{'Admin':'Administration'}}
for word,sv in [('delete','radera'),('anonymize','anonymisera')]:
 key=f'Type <pre class="badge badge-soft badge-neutral">{word}</pre> below to confirm'
 changes['hypha-hypha-core'][key]=f'Skriv <pre class="badge badge-soft badge-neutral">{sv}</pre> nedan för att bekräfta'
for name,m in changes.items():
 d=r/name;p=polib.pofile(str(d/'sv.po'));en=polib.pofile(str(d/'en.po'))
 src={(e.msgctxt,e.msgid):(e.msgstr or e.msgid) for e in en if e.msgid}
 rows=[]
 for e in p:
  if e.msgid not in m:continue
  assert e.msgstr and (e.msgstr==src[e.msgctxt,e.msgid] if e.msgid in ("delete","anonymize","Admin") else True)
  assert not e.fuzzy and not e.obsolete
  rows.append({'key':e.msgid,'before':e.msgstr,'after':m[e.msgid]});e.msgstr=m[e.msgid]
 assert len(rows)==len(m)
 p.save(str(d/'reviewed.po'))
 (d/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 qa=polib.POFile();qa.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
 for row in rows:qa.append(polib.POEntry(msgid=row['before'],msgstr=row['after']))
 qa.save(str(d/'changes.po'))
