import json
from pathlib import Path
import requests
P=Path(__file__).parent
E=dict(x.split('=',1) for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#'))
H={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'].strip().strip('"').strip("'"),'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};B='https://rest.api.transifex.com/resource_translations'; props=json.loads((P/'review-batch-043.json').read_text()); payload=[]
for x in props:
 q=requests.get(B+'/'+x['translation_id'],headers=H,timeout=60);q.raise_for_status(); got=q.json()['data']['attributes'].get('strings') or {}
 if got=={'other':x['target']}:continue
 if got!=x['old']:raise SystemExit('stale row '+str(x['row']))
 payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
if payload:
 q=requests.patch(B,headers=H,json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=120);print('PATCH',q.status_code);q.raise_for_status()
confirmed=[]
for x in props:
 q=requests.get(B+'/'+x['translation_id'],headers=H,timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings') or {}
 if actual!={'other':x['target']}:raise SystemExit('readback mismatch row '+str(x['row']))
 confirmed.append({**x,'readback':actual,'status':'readback-confirmed'})
(P/'review-batch-043-readback.json').write_text(json.dumps({'confirmed':confirmed},ensure_ascii=False,indent=2)+'\n')
print('submitted and readback-confirmed',len(confirmed))
