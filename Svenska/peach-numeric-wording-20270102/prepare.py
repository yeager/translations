from pathlib import Path
import sys,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
rules=[
 ('server','packa upp hela katalogen innan du kör Peach.exe','packa upp hela ZIP-filen och sedan köra Peach.exe från den uppackade katalogen'),
 ('dev','Granska bara de senaste N dagarna. Som standard 30.','Visa bara de senaste dagarna. Standardvärdet är 30 dagar.'),
]
def walk(x,path=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from walk(v,path+(k,))
 elif isinstance(x,str):yield path,x
rows=[]
for comp,before,after in rules:
 r=session.get(f'{BASE}/api/translations/peach/{comp}/sv/file/',timeout=90);r.raise_for_status()
 found=[(k,v) for k,v in walk(r.json()) if before in v]
 assert len(found)==1,(comp,len(found))
 k,v=found[0];assert all('.' not in x for x in k)
 rows.append({'component':comp,'key':'.'.join(k),'before':v,'after':v.replace(before,after)})
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for row in rows:
 r=session.get(f"{BASE}/api/translations/peach/{row['component']}/sv/file/",params={'format':'po'},timeout=90);r.raise_for_status()
 es=[e for e in polib.pofile(r.text) if e.msgstr==row['before']]
 assert len(es)==1
 e=es[0];e.msgstr=row['after'];q.append(e)
q.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
print('Prepared',len(rows))
