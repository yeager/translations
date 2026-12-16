import json
from pathlib import Path
import requests
P=Path(__file__).parent
E=dict(x.split('=',1) for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#'))
H={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'].strip().strip('"').strip("'"),'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};BASE='https://rest.api.transifex.com/resource_translations'
proposals=json.loads((P/'review-batch-026.json').read_text());ready=[]
for p in proposals:
 q=requests.get(BASE+'/'+p['translation_id'],headers=H,timeout=60);q.raise_for_status();old=q.json()['data']['attributes'].get('strings') or {};expected={**p['old'],'other':p['target']}
 if old==expected:continue
 if old!=p['old']:raise SystemExit('stale row '+str(p['row']))
 ready.append({'id':p['translation_id'],'attributes':{'strings':expected}})
if ready:
 q=requests.patch(BASE,headers=H,json={'data':[{'type':'resource_translations',**x} for x in ready]},timeout=120);print('PATCH',q.status_code,flush=True);q.raise_for_status()
confirmed=[]
for p in proposals:
 q=requests.get(BASE+'/'+p['translation_id'],headers=H,timeout=60);q.raise_for_status();got=q.json()['data']['attributes'].get('strings') or {};expected={**p['old'],'other':p['target']}
 if got!=expected:raise SystemExit('readback mismatch row '+str(p['row']))
 confirmed.append({**p,'readback':got,'status':'readback-confirmed'})
(P/'review-batch-026-readback.json').write_text(json.dumps({'confirmed':confirmed},ensure_ascii=False,indent=2)+'\n')
print('submitted and readback-confirmed',len(confirmed))
