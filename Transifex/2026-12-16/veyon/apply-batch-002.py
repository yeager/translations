import json
from pathlib import Path
import requests
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); byrow={i+1:r for i,r in enumerate(rows) if r['resource'].endswith(':addons')}
fixes=json.loads((P/'review-batch-002.json').read_text())
E=dict(x.split('=',1) for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#'));t=E['TRANSIFEX_TOKEN'].strip().strip('"').strip("'")
H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}; BASE='https://rest.api.transifex.com/resource_translations'
for f in fixes:
 r=byrow[f['row']];f['id']=r['translation_id'];f['source']=r['source_forms'];f['old']=r['target_forms'];f['new']={'other':f.pop('target')}
 assert f['id'] and f['old'].get('other') is not None, f['row']
# GET preflight and compare all old targets, so no concurrent edit is overwritten.
ready=[];errors=[]
for f in fixes:
 q=requests.get(BASE+'/'+f['id'],headers=H,timeout=60)
 if q.status_code!=200:errors.append({'row':f['row'],'stage':'preflight','status':q.status_code});continue
 old=q.json()['data']['attributes'].get('strings') or {}
 if old!=f['old']:errors.append({'row':f['row'],'stage':'stale','live':old});continue
 ready.append(f)
if errors: raise SystemExit(json.dumps(errors,ensure_ascii=False))
r=requests.patch(BASE,headers=H,json={'data':[{'type':'resource_translations','id':f['id'],'attributes':{'strings':f['new']}} for f in ready]},timeout=120)
print('PATCH',r.status_code)
r.raise_for_status();confirmed=[]
for f in ready:
 q=requests.get(BASE+'/'+f['id'],headers=H,timeout=60);q.raise_for_status();got=q.json()['data']['attributes'].get('strings') or {}
 if got!=f['new']: raise SystemExit(f"readback mismatch row {f['row']}")
 f['readback']=got;f['status']='readback-confirmed';confirmed.append(f)
(P/'review-batch-002-readback.json').write_text(json.dumps({'confirmed':confirmed},ensure_ascii=False,indent=2)+'\n')
print('confirmed',len(confirmed),'of',len(fixes))
