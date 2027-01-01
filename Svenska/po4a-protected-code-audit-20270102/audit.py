import sys,re,json,polib,pathlib
p=pathlib.Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/po4a/po4a-doc/sv/file/',params={'format':'po'},timeout=120);r.raise_for_status()
(p/'live.po').write_bytes(r.content)
po=polib.pofile(r.content.decode('utf-8'))
rows=[]
for e in po:
 if e.obsolete or not e.msgstr:continue
 def code(s):return re.findall(r'(?<![A-Z])([CF])<([^<>\n]+)>',s)
 a,b=code(e.msgid),code(e.msgstr)
 missing=[x for x in a if x not in b]
 if missing:rows.append(dict(source=e.msgid,target=e.msgstr,missing=missing,locations=e.occurrences))
(p/'candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Entries',len(po),'code candidates',len(rows))
for x in rows[:25]:print(x['missing'][:4],repr(x['source'][:95]),'=>',repr(x['target'][:100]))
