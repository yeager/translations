import json,time,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text(encoding='utf-8'))
token=next(line.split('=',1)[1].strip() for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};s=requests.Session()
def get(identifier):
 r=s.get(f'{base}/resource_translations/{identifier}',headers=headers,timeout=60);r.raise_for_status();return r.json()['data']
def patch(batch):
 payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in batch]}
 for attempt in range(6):
  r=s.patch(f'{base}/resource_translations',headers=headers,json=payload,timeout=90)
  if r.status_code not in (429,500,502,503,504):break
  time.sleep(min(2**attempt,20))
 if not r.ok:raise RuntimeError(f'PATCH failed HTTP {r.status_code}: {r.text[:1200]}')
# Freshly confirm every target is still blank before any write.
pre=[]
for x in rows:
 d=get(x['translation_id']);v=(d['attributes'].get('strings') or {}).get('other')
 if v not in (None,''):raise RuntimeError('Target changed after fetch; refusing overwrite: '+x['translation_id'])
 pre.append({'id':x['translation_id'],'before':v,'reviewed':d['attributes'].get('reviewed')})
(D/'pre-upload-readback.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for start in range(0,len(rows),20):patch(rows[start:start+20])
read=[]
for x in rows:
 d=get(x['translation_id']);a=d['attributes'];v=(a.get('strings') or {}).get('other')
 if v!=x['target']:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append({'id':x['translation_id'],'target':x['target'],'readback':v,'reviewed':a.get('reviewed')})
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Uploaded/readback verified:',len(read),'of',len(rows))
print('Reviewer flags true:',sum(x['reviewed'] is True for x in read))
