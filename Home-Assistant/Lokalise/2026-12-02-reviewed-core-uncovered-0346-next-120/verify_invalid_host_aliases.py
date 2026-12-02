import json,time,keyring,requests
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
D=Path(__file__).parent
aliases=json.loads((D/'invalid-host-aliases-live.json').read_text())
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605'
token=keyring.get_password('lokalise','api_token');assert token

def fetch(x):
 s=requests.Session();s.headers.update({'X-Api-Token':token,'Accept':'application/json'})
 for attempt in range(5):
  r=s.get(f"{base}/translations/{x['translation_id']}",params={'cache_bust':time.time_ns()},timeout=45)
  if r.status_code==429:
   time.sleep(float(r.headers.get('Retry-After','5')));continue
  r.raise_for_status();t=r.json()['translation']
  return {'key':x['key'],'key_id':x['key_id'],'translation_id':x['translation_id'],'en':x['en'],'sv':t['translation'],'is_unverified':t['is_unverified'],'is_reviewed':t['is_reviewed']}
 raise RuntimeError(f"rate limit persisted for {x['key']}")
results=[]
with ThreadPoolExecutor(max_workers=4) as pool:
 for f in as_completed([pool.submit(fetch,x) for x in aliases]):results.append(f.result())
results.sort(key=lambda x:x['key'])
assert len(results)==38 and all(x['en']=='Invalid hostname or IP address' for x in results)
assert all(x['sv']=='Värdadressen är ogiltig.' and x['is_unverified'] is False for x in results)
(D/'invalid-host-aliases-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('verified live aliases',len(results),'all canonical; all verified',all(not x['is_unverified'] for x in results))
