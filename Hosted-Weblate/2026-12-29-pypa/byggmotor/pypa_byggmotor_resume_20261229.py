import json,time,requests
from pathlib import Path
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
d=Path('pypa-byggmotor-review-20261229');a=json.loads((d/'audit.json').read_text())
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 if u['target']==[x['after']]:continue
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state'],x['id']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.2)
for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']],x['id']
(d/'verification.json').write_text(json.dumps({'verified':True,'count':len(a)},indent=2)+'\n')
print('Verified',len(a))
