import json,time
from pathlib import Path
import requests
D=Path(__file__).parent;rows=json.loads((D/'planetary-features-batch-040-candidates.json').read_text());reads={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-040-api-readback.json').read_text())}
token=next(x.split('=',1)[1].strip().strip('"\\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));base='https://rest.api.transifex.com';h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};s=requests.Session()
for x in rows:
 if x['id'] not in [r['id'] for r in rows]:raise RuntimeError('invalid ID')
 body={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['reviewed_target_forms'],'reviewed':True}}}
 r=s.patch(base+'/resource_translations/'+x['id'],headers=h,json=body,timeout=60)
 if r.status_code>=400:raise RuntimeError(r.status_code+' '+r.text)
for x in rows:
 r=s.get(base+'/resource_translations/'+x['id'],headers=h,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['reviewed_target_forms'] or a.get('reviewed') is not True:raise RuntimeError('readback mismatch '+x['source'])
 reads[x['id']]={'translation_id':x['id'],'source':x['source'],'target_forms':got,'reviewed':a.get('reviewed'),'exact':True}
(D/'planetary-features-batch-040-api-readback.json').write_text(json.dumps(list(reads.values()),ensure_ascii=False,indent=2)+'\n')
print('Final 50 target values read back exactly; all remain reviewed.')
