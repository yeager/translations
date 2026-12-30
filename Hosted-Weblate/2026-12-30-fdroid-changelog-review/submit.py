from pathlib import Path
import sys,json,time,requests
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'weblate-sv-batch-20261228'))
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
baseline=json.loads((p/'baseline.json').read_text())['client-changelog']
proposed=json.loads((p/'proposed.json').read_text())
result=[]
for u in baseline:
 i=u['id'];target=proposed[str(i)]
 if target==u['target'][0]:continue
 url=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(url,timeout=60)
 if not r.ok: result.append({'id':i,'read':r.status_code});continue
 live=r.json()
 if live['source']!=u['source'] or live['target']!=u['target']:
  result.append({'id':i,'skipped':'live changed'});continue
 r=s.patch(url,json={'target':[target],'state':20},timeout=60)
 entry={'id':i,'http':r.status_code}
 if r.ok:
  rr=s.get(url,timeout=60)
  entry['verified']=rr.ok and rr.json()['target']==[target]
 else: entry['error']=r.text[:350]
 result.append(entry)
 (p/'submission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print(i,entry,flush=True)
(p/'submission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
