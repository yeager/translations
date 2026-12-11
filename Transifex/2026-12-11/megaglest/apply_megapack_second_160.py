import json
from pathlib import Path
import requests
D=Path(__file__).parent;rows=json.load(open(D/'megapack-second-160-proposal.json'));T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};S=requests.Session();pre=[]
for x in rows:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'},timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=a.get('strings') or {}
 if any(z not in ('',None) for z in v.values()):raise SystemExit('Refusing nonblank preflight '+x['id'])
 pre.append({'id':x['id'],'resource':x['resource'],'before':v,'reviewed':a.get('reviewed')})
(D/'megapack-second-160-pre-upload.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
for resource in sorted({x['resource'] for x in rows}):
 group=[x for x in rows if x['resource']==resource]
 for i in range(0,len(group),50):
  part=group[i:i+50];r=S.patch('https://rest.api.transifex.com/resource_translations',headers=H,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in part]},timeout=120);r.raise_for_status()
reads=[]
for x in rows:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'},timeout=60);r.raise_for_status();v=r.json()['data']['attributes'].get('strings') or {}
 if v!=x['target_forms']:raise SystemExit('Readback mismatch '+x['id'])
 reads.append({'id':x['id'],'resource':x['resource'],'target':x['target_forms'],'readback':v})
(D/'megapack-second-160-readback.json').write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploaded':len(rows),'exact_readbacks':len(reads),'resources':sorted({x['resource'] for x in rows}),'reviewed_flags_not_changed':True}))
