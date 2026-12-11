import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN_FILE=Path.home()/'.config/l10n/transifex.env'
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-batch-008-candidate.json').read_text())
s=requests.Session()
for i,x in enumerate(items,1):
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status(); d=r.json()['data']; a=d['attributes']
 if a.get('reviewed') is not False or a.get('strings')!=x['target_forms']:
  raise SystemExit(f"Concurrent change at {i}: {x['source']!r}; reviewed={a.get('reviewed')}, target={a.get('strings')!r}")
body={'data':[{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{**x['target_forms'], 'other':x['target']},'reviewed':True}} for x in items]}
for attempt in range(6):
 r=s.patch(BASE+'/resource_translations',headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'},json=body,timeout=120)
 if r.status_code==429 or r.status_code>=500:
  time.sleep(min(2**attempt,30));continue
 r.raise_for_status();data=r.json()['data'];break
else: raise SystemExit('Bulk update repeatedly throttled or failed')
if len(data)!=len(items):raise SystemExit(f'Expected {len(items)} updated rows, got {len(data)}')
out=[]
by={x['translation_id']:x for x in items}
for d in data:
 a=d['attributes'];x=by[d['id']]
 out.append({'id':d['id'],'source':x['source'],'target':next(iter(a.get('strings',{}).values()),''),'reviewed':a.get('reviewed')})
if any(x['target']!=by[x['id']]['target'] or x['reviewed'] is not True for x in out):
 raise SystemExit('Bulk response did not confirm exact targets and reviewed flags')
(ROOT/'planetary-features-batch-008-api-response.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f'Updated {len(out)} Transifex rows; exact targets and reviewed=true confirmed in bulk response.')
