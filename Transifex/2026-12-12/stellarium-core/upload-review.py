import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'reviewed-core-candidates.json').read_text())
env=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip().strip('"\'') for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com'; h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};s=requests.Session()
# Preflight every exact row and ensure no concurrent reviewer changed it.
for i,x in enumerate(rows,1):
 r=s.get(base+'/resource_translations/'+x['translation_id'],headers=h,timeout=60)
 if r.status_code==429: time.sleep(2); r=s.get(base+'/resource_translations/'+x['translation_id'],headers=h,timeout=60)
 r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('reviewed') is not False or (a.get('strings') or {})!=x['target_forms']:
  raise SystemExit(f'Concurrent change at {i}: {x["source"]!r}; reviewed={a.get("reviewed")}; current={a.get("strings")!r}')
print('Preflight passed:',len(rows),flush=True)
for i,x in enumerate(rows,1):
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':x['reviewed_target_forms'],'reviewed':True}}}
 for n in range(8):
  r=s.patch(base+'/resource_translations/'+x['translation_id'],headers=h,json=body,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**n,20));continue
  r.raise_for_status();break
 else:raise RuntimeError('PATCH retry exhausted '+x['source'])
 if i%20==0:print(f'patched {i}/{len(rows)}',flush=True)
read=[]
for i,x in enumerate(rows,1):
 for n in range(8):
  r=s.get(base+'/resource_translations/'+x['translation_id'],headers=h,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**n,20));continue
  r.raise_for_status();break
 else:raise RuntimeError('GET retry exhausted '+x['source'])
 a=r.json()['data']['attributes'];got=a.get('strings') or {};exact=got==x['reviewed_target_forms'] and a.get('reviewed') is True
 read.append({'translation_id':x['translation_id'],'source':x['source'],'target_forms':got,'reviewed':a.get('reviewed'),'exact':exact})
 if not exact:raise RuntimeError('Readback mismatch '+x['source'])
 if i%20==0:print(f'readback {i}/{len(rows)}',flush=True)
(D/'stellarium-core-review-batch-20261212-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print('Exact readback:',len(read),'of',len(rows),'; translations corrected:',sum(x['target_forms']!=x['reviewed_target_forms'] for x in rows),flush=True)
