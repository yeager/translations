import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com';H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-batch-014-candidate.json').read_text());s=requests.Session()
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
 original=x['target_forms'].get('other') or next(iter(x['target_forms'].values()),'')
 if a.get('reviewed') is not False or a.get('strings',{}).get('other')!=original:
  raise SystemExit(f'Concurrent update: {x["key"]!r}; reviewed={a.get("reviewed")}; target={a.get("strings",{}).get("other")!r}')
print('Preflight passed:',len(items),'unreviewed rows unchanged.')
written=[]
for x in items:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for attempt in range(7):
  r=s.patch(BASE+'/resource_translations/'+x['translation_id'],headers={**H,'Content-Type':'application/vnd.api+json'},json=body,timeout=90)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
  r.raise_for_status();a=r.json()['data']['attributes'];break
 else:raise SystemExit('Repeated Transifex API failure')
 if a.get('strings',{}).get('other')!=x['target'] or a.get('reviewed') is not True:raise SystemExit('PATCH response mismatch')
 written.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['key'],'target':x['target'],'reviewed':True})
readback=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other')
 if target!=x['target'] or a.get('reviewed') is not True:raise SystemExit(f'Independent readback mismatch: {x["key"]!r}')
 readback.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['key'],'target':target,'reviewed':True})
for fn,data in [('planetary-features-batch-014-api-response.json',written),('planetary-features-batch-014-api-readback.json',readback)]:
 (ROOT/fn).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Exact text and reviewed=true independently verified for',len(readback),'rows.')
