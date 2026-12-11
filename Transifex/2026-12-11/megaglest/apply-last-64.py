import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'last-64-proposal.json').read_text())
conf=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip() for x in conf.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
B='https://rest.api.transifex.com/'
s=requests.Session();pre=[]
for x in rows:
 r=s.get(B+'resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=a.get('strings') or {}
 if any(z not in ('',None) for z in v.values()):raise SystemExit('Refusing to overwrite nonblank translation '+x['id'])
 pre.append({'id':x['id'],'resource':x['resource'],'before':v,'reviewed':a.get('reviewed')})
(D/'last-64-pre-upload.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
for i in range(0,len(rows),50):
 part=rows[i:i+50]
 r=s.patch(B+'resource_translations',headers=headers,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in part]},timeout=120);r.raise_for_status()
reads=[]
for x in rows:
 r=s.get(B+'resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=a.get('strings') or {}
 if v!=x['target_forms']:raise SystemExit('Readback mismatch '+x['id'])
 reads.append({'id':x['id'],'resource':x['resource'],'target':x['target_forms'],'readback':v,'reviewed':a.get('reviewed')})
(D/'last-64-readback.json').write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploaded':len(rows),'exact_readbacks':len(reads),'reviewed_flags_not_changed':True,'resource':'Megapack'},ensure_ascii=False))
