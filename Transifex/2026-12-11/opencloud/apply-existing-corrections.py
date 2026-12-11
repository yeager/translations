import json,time
from pathlib import Path
import requests
D=Path(__file__).parent;rows=json.loads((D/'existing-corrections-proposal.json').read_text(encoding='utf-8'))
token=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};s=requests.Session()
def get(i):
 r=s.get(f'{base}/resource_translations/{i}',headers=headers,timeout=60);r.raise_for_status();return r.json()['data']
pre=[]
for x in rows:
 d=get(x['translation_id']);current=d['attributes'].get('strings') or {}
 for f,v in x['before_forms'].items():
  if current.get(f)!=v:raise RuntimeError('Current translation differs from audited snapshot; refusing overwrite: '+x['translation_id'])
 pre.append({'id':x['translation_id'],'resource':x['resource'],'before':current,'target':x['target_forms']})
(D/'existing-corrections-pre-upload.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
groups={}
for x in rows:groups.setdefault(x['resource'],[]).append(x)
for resource,batch in groups.items():
 for start in range(0,len(batch),20):
  payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in batch[start:start+20]]}
  for attempt in range(6):
   r=s.patch(f'{base}/resource_translations',headers=headers,json=payload,timeout=90)
   if r.status_code not in (429,500,502,503,504):break
   time.sleep(min(2**attempt,20))
  if not r.ok:raise RuntimeError(f'PATCH failed for {resource}: HTTP {r.status_code}: {r.text[:1000]}')
read=[]
for x in rows:
 d=get(x['translation_id']);actual=d['attributes'].get('strings') or {}
 for f,v in x['target_forms'].items():
  if actual.get(f)!=v:raise RuntimeError('Exact correction readback mismatch: '+x['translation_id'])
 read.append({'id':x['translation_id'],'resource':x['resource'],'target':x['target_forms'],'readback':actual})
(D/'existing-corrections-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print('Corrected and exact-readback verified:',len(read),'records across',len(groups),'resources')
