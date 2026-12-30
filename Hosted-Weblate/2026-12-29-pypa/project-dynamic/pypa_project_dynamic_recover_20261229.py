from auth import token
from pathlib import Path
import requests,json,time
p=Path(__file__).resolve().parent/'pypa-project-dynamic-review-20261229'
a=json.loads((p/'audit.json').read_text())
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
for x in a:
 r=s.get(x['url'],params={'_':time.time_ns()},timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[x['source']],x['id']
 if u['target']==[x['after']]:continue
 assert u['target']==[x['before']] and u['state']==x['state'],x['id']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status();time.sleep(.2)
for x in a:
 r=s.get(x['url'],params={'_':time.time_ns()},timeout=60);r.raise_for_status()
 assert r.json()['target']==[x['after']],x['id']
(p/'verification.json').write_text(json.dumps({'verified':True,'count':len(a),'recovery':'rechecked every unit via API'},indent=2)+'\n')
print('Verified',len(a))
