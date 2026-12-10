import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'))
token=next(line.split('=',1)[1].strip() for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
def get(identifier):
 r=requests.get(f'{base}/resource_translations/{identifier}',headers=headers,timeout=60);r.raise_for_status();return r.json()['data']
def patch(identifier,value):
 payload={'data':[{'id':identifier,'type':'resource_translations','attributes':{'strings':{'other':value}}}]}
 for attempt in range(5):
  r=requests.patch(f'{base}/resource_translations',headers=headers,json=payload,timeout=90)
  if r.status_code not in (429,500,502,503,504):break
  time.sleep(2**attempt)
 if not r.ok:raise RuntimeError(f'PATCH failed {identifier}: HTTP {r.status_code} {r.text[:1000]}')
pre=[]
for x in rows:
 d=get(x['translation_id']);v=(d['attributes'].get('strings') or {}).get('other')
 if v not in (None,'',x['target']):raise RuntimeError(f"Translation changed: {x['translation_id']}")
 pre.append({'id':x['translation_id'],'current':v,'reviewed':d['attributes'].get('reviewed')})
 if v!=x['target']:patch(x['translation_id'],x['target'])
(D/'pre-upload-readback.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
read=[]
for x in rows:
 d=get(x['translation_id']);a=d['attributes'];v=(a.get('strings') or {}).get('other')
 if v!=x['target']:raise RuntimeError(f"Readback mismatch {x['translation_id']}")
 read.append({'id':x['translation_id'],'target':x['target'],'readback':v,'reviewed':a.get('reviewed')})
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Uploaded and verified',len(read),'translations; exact readback for all.')
print('Reviewer flags true:',sum(x['reviewed'] is True for x in read),'of',len(read))
