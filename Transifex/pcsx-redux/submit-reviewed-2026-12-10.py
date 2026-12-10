import json
from pathlib import Path
import requests

base=Path(__file__).parent
changes=json.loads((base/'reviewed-changes-2026-12-10.json').read_text())['changes']
env=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
pre=[]
for x in changes:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=60);r.raise_for_status()
 current=(r.json()['data']['attributes'].get('strings') or {}).get('other')
 if current!=x['before']:
  raise SystemExit('Preflight mismatch; refusing overwrite: '+x['id'])
 pre.append({'id':x['id'],'before':current,'target':x['translation']})
print('Preflight unchanged targets:',len(pre))
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
for start in range(0,len(changes),50):
 batch=changes[start:start+50]
 payload={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['translation']}}} for x in batch]}
 r=s.patch('https://rest.api.transifex.com/resource_translations',json=payload,timeout=120)
 print('PATCH',start+1,'-',start+len(batch),r.status_code)
 r.raise_for_status()
s.headers.pop('Content-Type',None)
verified=[]
for x in changes:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=60);r.raise_for_status()
 current=(r.json()['data']['attributes'].get('strings') or {}).get('other')
 if current!=x['translation']:
  raise SystemExit('Readback mismatch: '+x['id'])
 verified.append({'id':x['id'],'translation':current,'readback_verified':True})
receipt={'resource':json.loads((base/'current-inventory-2026-12-10.json').read_text())['resource'],'language':'l:sv','submitted':len(changes),'verified':len(verified),'preflight':pre,'readback':verified}
(base/'api-upload-readback-2026-12-10.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('Readback verified:',len(verified))
