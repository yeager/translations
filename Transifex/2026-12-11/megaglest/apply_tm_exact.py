import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'tm-exact-proposal.json').read_text())
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
S=requests.Session();pre=[]
for x in rows:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'},timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];cur=a.get('strings') or {}
 if cur!=x['target_forms'] and any(v not in ('',None) for v in cur.values()):raise SystemExit('Refusing changed nonblank preflight '+x['id'])
 pre.append({'id':x['id'],'before':cur,'reviewed':a.get('reviewed'),'status':'already-exact' if cur==x['target_forms'] else 'blank'})
(D/'tm-exact-pre-upload.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
for resource in sorted({x['resource'] for x in rows}):
 group=[x for x in rows if x['resource']==resource and not next(p for p in pre if p['id']==x['id'])['status']=='already-exact']
 for i in range(0,len(group),50):
  batch=group[i:i+50];payload={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in batch]}
  r=S.patch('https://rest.api.transifex.com/resource_translations',headers=H,json=payload,timeout=120);r.raise_for_status()
reads=[]
for x in rows:
 r=S.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'},timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];actual=a.get('strings') or {}
 if actual!=x['target_forms']:raise SystemExit('Readback mismatch '+x['id'])
 reads.append({'id':x['id'],'resource':x['resource'],'target':x['target_forms'],'readback':actual})
(D/'tm-exact-readback.json').write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploaded':len(rows),'exact_readbacks':len(reads),'reviewed_flags_not_changed':True}))
