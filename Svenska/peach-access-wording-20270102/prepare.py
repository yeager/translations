from pathlib import Path
import sys,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
rules=[
 ('server','bara en får ändra databasen, den andra är skrivskyddad','bara en får ändra databasen, den andra har endast läsåtkomst'),
 ('cli','ange sedan ett åtkomstlösenord eller stäng av inloggningen','ange sedan ett åtkomstlösenord eller välj att inte kräva inloggning'),
]
rows=[]
def walk(x,path=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from walk(v,path+(k,))
 elif isinstance(x,str):yield path,x
for comp,before,after in rules:
 url=f'{BASE}/api/translations/peach/{comp}/sv/file/'
 r=session.get(url,timeout=90);r.raise_for_status()
 matches=[(k,v) for k,v in walk(r.json()) if before in v]
 assert len(matches)==1,(comp,len(matches))
 k,v=matches[0]
 assert all('.' not in x for x in k)
 rows.append({'component':comp,'key':'.'.join(k),'before':v,'after':v.replace(before,after)})
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(rows))
