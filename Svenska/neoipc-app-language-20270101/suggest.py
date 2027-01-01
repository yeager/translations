from pathlib import Path
import sys,json,time
r=Path(__file__).parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session
changes={c['source']:c for c in json.loads((r/'changes.json').read_text())}
units=json.loads((r/'units.json').read_text());results=[]
for u in units:
 c=changes[u['source'][0]]
 q=session.get(u['url'],timeout=60);q.raise_for_status();live=q.json()
 if live['target'][0]!=c['before'] or live['state']==100:
  results.append({'source':c['source'],'status':'changed or read-only'});continue
 endpoint=u['url']+'suggestions/'
 q=session.get(endpoint,timeout=60);q.raise_for_status()
 exists=any(x.get('target')==[c['after']] for x in q.json().get('results',[]))
 if not exists:
  time.sleep(1)
  q=session.post(endpoint,json={'target':[c['after']]},timeout=60)
  if q.status_code==429:raise SystemExit('Rate limited; stop and inspect before retry')
  q.raise_for_status()
  time.sleep(1)
 q=session.get(endpoint,timeout=60);q.raise_for_status()
 verified=any(x.get('target')==[c['after']] for x in q.json().get('results',[]))
 results.append({'source':c['source'],'verified_suggestion':verified})
(r/'result.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
assert all(x.get('verified_suggestion') for x in results)
print('Verified suggestions',len(results))
