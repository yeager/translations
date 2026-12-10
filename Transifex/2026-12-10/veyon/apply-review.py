import json
from pathlib import Path
import requests
import time

D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'))
token=next(line.split('=',1)[1].strip() for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com'
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
def get(identifier):
 r=requests.get(f'{base}/resource_translations/{identifier}',headers=h,timeout=60);r.raise_for_status();return r.json()['data']
# Revalidate each entry immediately before writing. Accept only blank or exact target values.
pre=[]
for row in rows:
 data=get(row['translation_id']); current=data['attributes'].get('strings') or {}
 expected=({'one':row['target_one'],'other':row['target_other']} if row['pluralized'] else {'other':row['target']})
 if current and current!=expected: raise RuntimeError(f"Translation changed to a different value: {row['translation_id']}")
 pre.append({'id':row['translation_id'],'current':current,'reviewed':data['attributes'].get('reviewed')})
 if current!=expected:
  payload={'data':[{'id':row['translation_id'],'type':'resource_translations','attributes':{'strings':expected}}]}
  for attempt in range(5):
   response=requests.patch(f"{base}/resource_translations",headers=h,json=payload,timeout=90)
   if response.status_code not in (429,500,502,503,504): break
   time.sleep(2**attempt)
  if not response.ok: raise RuntimeError(f"PATCH failed for {row['translation_id']}: HTTP {response.status_code} {response.text[:1000]}")
(D/'pre-upload-readback.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
read=[]
for row in rows:
 data=get(row['translation_id']);a=data['attributes'];value=a.get('strings') or {}
 expected=({'one':row['target_one'],'other':row['target_other']} if row['pluralized'] else {'other':row['target']})
 if value!=expected: raise RuntimeError(f"Readback mismatch: {row['translation_id']} expected {expected!r}, got {value!r}")
 read.append({'id':row['translation_id'],'target':expected,'readback':value,'reviewed':a.get('reviewed')})
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Uploaded and verified',len(read),'translations; readback exact for all rows.')
print('Reviewer flags true:',sum(x['reviewed'] is True for x in read),'of',len(read))
