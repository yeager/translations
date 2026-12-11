import json
from pathlib import Path
import requests
D=Path(__file__).parent;rows=json.load(open(D/'megapack-first-160-proposal.json'));reads=json.load(open(D/'megapack-first-160-readback.json'));old={x['id']:x['target'] for x in reads};T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};updates=[]
for x in rows:
 if old[x['id']]==x['target_forms']:continue
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=60);r.raise_for_status();v=r.json()['data']['attributes'].get('strings') or {}
 if v!=old[x['id']]:raise SystemExit('Refuse unexpected current value '+x['id'])
 updates.append(x)
for resource in sorted({x['resource'] for x in updates}):
 group=[x for x in updates if x['resource']==resource]
 for i in range(0,len(group),50):
  part=group[i:i+50];r=requests.patch('https://rest.api.transifex.com/resource_translations',headers={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'},json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in part]},timeout=120);r.raise_for_status()
for x in updates:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=60);r.raise_for_status();v=r.json()['data']['attributes'].get('strings') or {}
 if v!=x['target_forms']:raise SystemExit('Readback mismatch '+x['id'])
 y=next(y for y in reads if y['id']==x['id']);y['target']=v;y['readback']=v
(D/'megapack-first-160-readback.json').write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'corrected_records':len(updates),'verified_total':len(reads)}))
