import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=json.loads((D/'project.json').read_text()); rid=json.loads((D/'resource.json').read_text())['id']
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((D/'rows.json').read_text()); fixes={x['source']:x for x in json.loads((D/'review-corrections-1201-1253.json').read_text())}; payload=[]
for x in rows[1200:]:
 f=fixes.get(x['key'])
 if f and f['target']!=x['target']: payload.append({'id':x['target_id'],'type':'resource_translations','attributes':{'strings':{'other':f['target']}}})
print('updates',len(payload))
s.headers.update({'Content-Type':'application/vnd.api+json;profile="bulk"'})
for start in range(0,len(payload),25):
 batch=payload[start:start+25]; resp=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':batch},timeout=60)
 if not resp.ok: print('failed',resp.status_code,resp.text[:1000]); resp.raise_for_status()
 (D/f'final-upload-receipt-{start//25+1}.json').write_text(json.dumps(resp.json(),ensure_ascii=False,indent=2))
# read back all rows for the final range and save evidence
ids=[x['id'] for x in rows[1200:]]
rr=s.get('https://rest.api.transifex.com/resource_translations',params={'filter[resource]':rid,'filter[language]':'l:sv'},timeout=60);rr.raise_for_status()
all_data=rr.json()['data'];
while rr.json().get('links',{}).get('next'):
 rr=s.get(rr.json()['links']['next'],timeout=60); rr.raise_for_status(); all_data+=rr.json()['data']
tm={x['relationships']['resource_string']['data']['id']:x for x in all_data}; checks=[]
for x in rows[1200:]:
 y=tm.get(x['id']); val=((y or {}).get('attributes',{}).get('strings') or {}).get('other',''); expected=fixes.get(x['key'],{}).get('target',x['target']); checks.append({'source':x['key'],'expected':expected,'actual':val,'match':val==expected})
(D/'final-53-readback.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)); print('readback',sum(x['match'] for x in checks),'/',len(checks))
if not all(x['match'] for x in checks): raise SystemExit('readback mismatch')
