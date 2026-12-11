import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com';H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-batch-010-candidate.json').read_text())
s=requests.Session();upload=[x for x in items if not x.get('reviewed_before')]
for i,x in enumerate(upload,1):
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('reviewed') is not False or a.get('strings',{}).get('other')!=x['previous_target']:
  raise SystemExit(f'Concurrent update {i}: {x["source"]!r}; reviewed={a.get("reviewed")}; target={a.get("strings",{}).get("other")!r}')
print('Preflight passed:',len(upload),'unreviewed rows unchanged.')
body={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}} for x in upload]}
for attempt in range(6):
 r=s.patch(BASE+'/resource_translations',headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'},json=body,timeout=120)
 if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
 r.raise_for_status();data=r.json()['data'];break
else:raise SystemExit('Bulk update repeatedly throttled or failed')
if len(data)!=len(upload):raise SystemExit(f'expected {len(upload)}, got {len(data)}')
by={x['translation_id']:x for x in upload};response=[]
for d in data:
 a=d['attributes'];x=by[d['id']];target=a.get('strings',{}).get('other')
 if target!=x['target'] or a.get('reviewed') is not True:raise SystemExit('bulk response mismatch')
 response.append({'translation_id':d['id'],'source':x['source'],'target':target,'reviewed':True})
(ROOT/'planetary-features-batch-010-api-response.json').write_text(json.dumps(response,ensure_ascii=False,indent=2)+'\n')
# Independent GET of every row in the 25-row review, including the row concurrently reviewed before this upload.
readback=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other')
 if target!=x['target'] or a.get('reviewed') is not True:raise SystemExit(f'readback mismatch: {x["source"]!r}, {target!r}, {a.get("reviewed")}')
 readback.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':x['source'],'target':target,'reviewed':True,'context':x['context']})
(ROOT/'planetary-features-batch-010-api-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
print('Verified all',len(readback),'reviewed targets by independent GET; uploaded',len(upload),'.')
