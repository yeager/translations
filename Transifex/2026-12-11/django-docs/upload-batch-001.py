import json, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests

D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((D/'batch-001-proposal.json').read_text())
S=requests.Session()
def fetch(x):
 r=S.get(BASE+'/resource_translations/'+x['id'],params={'include':'resource_string'},headers=H,timeout=60);r.raise_for_status();body=r.json();a=body['data']['attributes']
 inc={z['id']:z for z in body.get('included',[])}
 rel=body['data'].get('relationships',{}).get('resource_string',{}).get('data',{}).get('id')
 src=(inc.get(rel,{}).get('attributes',{}).get('strings') or {}).get('other')
 return {'id':x['id'],'source':src,'target':a.get('strings') or {},'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
with ThreadPoolExecutor(max_workers=6) as pool:before=list(pool.map(fetch,items))
for x,b in zip(items,before):
 if b['source']!=x['source']:raise SystemExit(f"Source changed for {x['id']}")
 if any((b['target'] or {}).values()):raise SystemExit(f"Target no longer empty for {x['id']}; aborting without writes")
 if b['fuzzy'] is True:raise SystemExit(f"Fuzzy row detected for {x['id']}; aborting without writes")
(D/'batch-001-pre-upload-readback.json').write_text(json.dumps(before,ensure_ascii=False,indent=2)+'\n')
body={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in items]}
Hbulk={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
r=S.patch(BASE+'/resource_translations',headers=Hbulk,json=body,timeout=120);r.raise_for_status()
(D/'batch-001-api-response.json').write_text(json.dumps(r.json(),ensure_ascii=False,indent=2)+'\n')
def verify(x):
 for n in range(5):
  q=S.get(BASE+'/resource_translations/'+x['id'],headers=H,timeout=60)
  if q.status_code in (429,500,502,503,504):time.sleep(2**n);continue
  q.raise_for_status();a=q.json()['data']['attributes'];got=(a.get('strings') or {}).get('other')
  if got!=x['target']:raise SystemExit(f"Readback mismatch for {x['id']}")
  return {'id':x['id'],'source':x['source'],'target':got,'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
 raise RuntimeError(f"Readback retries exhausted for {x['id']}")
with ThreadPoolExecutor(max_workers=6) as pool:after=list(pool.map(verify,items))
(D/'batch-001-api-readback.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
print(f'Uploaded {len(after)} strings; independent readback matched every target. reviewed flags: {sum(x["reviewed"] is True for x in after)}/{len(after)}; fuzzy flags: {sum(x["fuzzy"] is True for x in after)}')
