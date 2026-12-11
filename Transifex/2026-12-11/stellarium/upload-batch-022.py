import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com';H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-batch-022-candidate.json').read_text());s=requests.Session()
ready=[]; already=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];current=a.get('strings',{}).get('other')
 if a.get('reviewed') is True and current==x['target']:
  already.append(x)
 elif a.get('reviewed') is False and current==x['original_target']:
  ready.append(x)
 else:
  raise SystemExit(f'Concurrent update: {x["key"]!r}; reviewed={a.get("reviewed")}; target={current!r}')
print('Preflight passed:',len(ready),'unchanged unreviewed rows;',len(already),'already reviewed exact by another contributor (not resubmitting).')
written=[]
for x in ready:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for attempt in range(7):
  r=s.patch(BASE+'/resource_translations/'+x['translation_id'],headers={**H,'Content-Type':'application/vnd.api+json'},json=body,timeout=90)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
  r.raise_for_status();a=r.json()['data']['attributes'];break
 else:raise SystemExit('Repeated Transifex API failure')
 if a.get('strings',{}).get('other')!=x['target'] or a.get('reviewed') is not True:raise SystemExit('PATCH response mismatch')
 written.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['source'],'target':x['target'],'reviewed':True})
readback=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other')
 if target!=x['target'] or a.get('reviewed') is not True:raise SystemExit(f'Independent readback mismatch: {x["key"]!r}')
 readback.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['source'],'target':target,'reviewed':True,'submitted_in_batch':x in ready})
for fn,data in [('planetary-features-batch-022-api-response.json',written),('planetary-features-batch-022-api-readback.json',readback),('planetary-features-batch-022-already-reviewed.json',[{'translation_id':x['translation_id'],'source':x['source'],'target':x['target'],'reviewed':True} for x in already])]:
 (ROOT/fn).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Exact text and reviewed=true independently verified for',len(readback),'rows;',len(written),'uploaded by this batch.')
