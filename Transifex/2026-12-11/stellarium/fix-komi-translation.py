import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN_FILE=Path.home()/'.config/l10n/transifex.env'
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'; H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-concurrent-after-batch-008-review.json').read_text())
x=next(i for i in items if i['source']=='Komi wood spirit.')
s=requests.Session(); r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status(); d=r.json()['data']; a=d['attributes']
if a.get('strings',{}).get('other') not in (x['previous_target'], x['target']):
 raise SystemExit('Current row differs from reviewed preflight; refusing to overwrite')
body={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}]}
for attempt in range(6):
 r=s.patch(BASE+'/resource_translations',headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'},json=body,timeout=90)
 if r.status_code==429 or r.status_code>=500: time.sleep(min(2**attempt,30));continue
 r.raise_for_status();data=r.json()['data'];break
else: raise SystemExit('Transifex bulk patch repeatedly failed')
assert data[0]['attributes']['strings']=={'other':x['target']}
# Independent live readback
r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status(); d=r.json()['data']; a=d['attributes']
assert a.get('strings',{}).get('other')==x['target'] and a.get('reviewed') is True
(ROOT/'planetary-features-concurrent-after-batch-008-api-readback.json').write_text(json.dumps({'id':x['translation_id'],'source':x['source'],'target':a['strings']['other'],'reviewed':a['reviewed'],'exact':True},ensure_ascii=False,indent=2)+'\n')
print('Corrected Komi translation; independent API readback confirms exact target and reviewed=true.')
