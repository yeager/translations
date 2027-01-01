from pathlib import Path
import sys,time,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
p=Path(__file__).resolve().parent
projects=['po4a','easyeffects','pypa','f-droid','neoipc','unvanquished','hypha','tuxemon','nelson','noark','peach']
out=[]
for project in projects:
 r=session.get(f'{BASE}/api/projects/{project}/languages/',timeout=40)
 if r.status_code==429:
  raise SystemExit('Rate limited; retry after '+r.headers.get('Retry-After','later'))
 if r.ok:
  row=next((x for x in r.json() if x['code']=='sv'),None)
  out.append({'project':project,'http':r.status_code,'swedish':{k:row.get(k) for k in ['total','translated','fuzzy','untranslated','suggestions','last_change']} if row else None})
 else:out.append({'project':project,'http':r.status_code})
 time.sleep(.5)
(p/'inventory.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for x in out:print(x)
