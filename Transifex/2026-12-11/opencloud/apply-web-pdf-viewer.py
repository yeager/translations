import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'web-pdf-viewer-review-proposal.json').read_text(encoding='utf-8'))
token=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};s=requests.Session()
def get(i):
 r=s.get(f'{base}/resource_translations/{i}',headers=headers,timeout=60);r.raise_for_status();return r.json()['data']
# Mandatory blank preflight per exact translation ID.
pre=[]
for x in rows:
 d=get(x['translation_id']); current=d['attributes'].get('strings') or {}
 if any((v or '').strip() for v in current.values()):raise RuntimeError('Target no longer blank; refusing overwrite: '+x['translation_id'])
 pre.append({'id':x['translation_id'],'before':current,'reviewed':d['attributes'].get('reviewed')})
(D/'web-pdf-viewer-pre-upload.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
for start in range(0,len(rows),20):
 batch=rows[start:start+20]
 payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in batch]}
 for attempt in range(6):
  r=s.patch(f'{base}/resource_translations',headers=headers,json=payload,timeout=90)
  if r.status_code not in (429,500,502,503,504):break
  time.sleep(min(2**attempt,20))
 if not r.ok:raise RuntimeError(f'PATCH failed HTTP {r.status_code}: {r.text[:1000]}')
read=[]
for x in rows:
 d=get(x['translation_id']);a=d['attributes'];actual=a.get('strings') or {}
 for form,target in x['target_forms'].items():
  if actual.get(form)!=target:raise RuntimeError(f'Exact {form} readback mismatch for {x["translation_id"]}')
 if a.get('reviewed') is True: pass
 read.append({'id':x['translation_id'],'target_forms':x['target_forms'],'readback':actual,'reviewed':a.get('reviewed')})
(D/'web-pdf-viewer-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print('Uploaded and exact-readback verified:',len(read),'of',len(rows))
print('Reviewed flags true:',sum(x['reviewed'] is True for x in read))
