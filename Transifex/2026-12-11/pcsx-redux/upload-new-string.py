import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com';H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'new-string-candidate.json').read_text()); assert len(items)==1
x=items[0];s=requests.Session();url=BASE+'/resource_translations/'+x['translation_id']
r=s.get(url,headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
if (a.get('strings') or {}).get('other','')!='' or a.get('reviewed') is not False or a.get('fuzzy') is True:
 raise SystemExit(f'Concurrent update; preserving current row (reviewed={a.get("reviewed")}, fuzzy={a.get("fuzzy")}, target={a.get("strings",{}).get("other")!r})')
readback_before={'translation_id':x['translation_id'],'source':x['source'],'target':(a.get('strings') or {}).get('other',''),'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
for attempt in range(7):
 r=s.patch(url,headers={**H,'Content-Type':'application/vnd.api+json'},json=body,timeout=90)
 if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
 r.raise_for_status();a=r.json()['data']['attributes'];break
else:raise SystemExit('Repeated Transifex API failure')
if (a.get('strings') or {}).get('other')!=x['target']:raise SystemExit('PATCH response text mismatch')
response={'translation_id':x['translation_id'],'source':x['source'],'target':(a.get('strings') or {}).get('other'),'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
r=s.get(url,headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
if (a.get('strings') or {}).get('other')!=x['target']:raise SystemExit('Independent GET readback mismatch')
readback={'translation_id':x['translation_id'],'source':x['source'],'target':(a.get('strings') or {})['other'],'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy'),'preflight':readback_before}
for name,data in [('api-response.json',response),('api-readback.json',readback)]:
 (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Uploaded and independently read back exact target; reviewer flag remains',a.get('reviewed'))
