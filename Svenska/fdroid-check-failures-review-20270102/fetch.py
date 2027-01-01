import sys,json,time
from pathlib import Path
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
rows=[]
for c in ['f-droid','fdroidserver','fdroiddata','website-tutorials']:
 u=f'{BASE}/api/translations/f-droid/{c}/sv/units/'
 r=session.get(u,params={'q':'has:check','page_size':100},timeout=90);r.raise_for_status()
 j=r.json()
 for x in j['results']:
  rows.append(dict(component=c,id=x['id'],context=x.get('context'),source=x['source'],target=x['target'],state=x['state']))
 time.sleep(1)
(p/'units.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for x in rows:print(x['component'],x['context'],repr(x['source'][0][:130]),'=>',repr(x['target'][0][:130]))
