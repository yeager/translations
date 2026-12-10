import json,time,requests
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'))
token=next(line.split('=',1)[1].strip() for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};s=requests.Session()
def get(identifier):
 r=s.get(f'{base}/resource_translations/{identifier}',headers=headers,timeout=60);r.raise_for_status();return r.json()['data']
def patch(attrs):
 payload={'data':[{'id':i,'type':'resource_translations','attributes':a} for i,a in attrs]}
 for attempt in range(6):
  r=s.patch(f'{base}/resource_translations',headers=headers,json=payload,timeout=90)
  if r.status_code not in (429,500,502,503,504):break
  time.sleep(min(2**attempt,20))
 if not r.ok:raise RuntimeError(f'PATCH failed HTTP {r.status_code}: {r.text[:1200]}')
pre=[]
for x in rows:
 d=get(x['translation_id']);a=d['attributes'];v=(a.get('strings') or {}).get('other')
 if v not in (None,''):raise RuntimeError('Target changed after fetch; refusing overwrite: '+x['translation_id'])
 pre.append({'id':x['translation_id'],'before':v,'reviewed_before':a.get('reviewed')})
(D/'pre-upload-readback.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for resource in dict.fromkeys(x['resource_id'] for x in rows):
 batch=[x for x in rows if x['resource_id']==resource]
 patch([(x['translation_id'],{'strings':{'other':x['target']}}) for x in batch])
for x in rows:
 d=get(x['translation_id']);v=(d['attributes'].get('strings') or {}).get('other')
 if v!=x['target']:raise RuntimeError('Target readback mismatch: '+x['translation_id'])
for resource in dict.fromkeys(x['resource_id'] for x in rows):
 batch=[x for x in rows if x['resource_id']==resource]
 patch([(x['translation_id'],{'reviewed':True}) for x in batch])
read=[]
for x in rows:
 d=get(x['translation_id']);a=d['attributes'];v=(a.get('strings') or {}).get('other')
 if v!=x['target']:raise RuntimeError('Final target readback mismatch: '+x['translation_id'])
 if a.get('reviewed') is not True:raise RuntimeError('Review flag readback mismatch: '+x['translation_id'])
 read.append({'id':x['translation_id'],'target':x['target'],'readback':v,'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Uploaded, marked reviewed, and exact-readback verified:',len(read),'of',len(rows))
