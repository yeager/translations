import json
from pathlib import Path
import requests
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); addons=[r for r in rows if r['resource'].endswith(':addons_4_10')]
proposals=json.loads((P/'review-batch-010.json').read_text())
E=dict(x.split('=',1) for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#'))
t=E['TRANSIFEX_TOKEN'].strip().strip('"').strip("'")
H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}; BASE='https://rest.api.transifex.com/resource_translations'
fixes=[]; seen=set()
for p in proposals:
 r=addons[p['row']-1]; assert p['row'] not in seen; seen.add(p['row'])
 old=r['target_forms']; new=dict(old); new['other']=p['target']
 if old!=new: fixes.append({'row':p['row'],'id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':old,'new':new,'basis':p['basis']})
ready=[];errors=[]
for f in fixes:
 q=requests.get(BASE+'/'+f['id'],headers=H,timeout=60)
 if q.status_code!=200: errors.append({'row':f['row'],'status':q.status_code});continue
 old=q.json()['data']['attributes'].get('strings') or {}
 if old!=f['old']: errors.append({'row':f['row'],'stage':'stale','expected':f['old'],'live':old})
 else: ready.append(f)
if errors: raise SystemExit(json.dumps(errors,ensure_ascii=False))
if ready:
 q=requests.patch(BASE,headers=H,json={'data':[{'type':'resource_translations','id':f['id'],'attributes':{'strings':f['new']}} for f in ready]},timeout=120)
 print('PATCH',q.status_code);q.raise_for_status()
confirmed=[]
for f in ready:
 q=requests.get(BASE+'/'+f['id'],headers=H,timeout=60);q.raise_for_status(); got=q.json()['data']['attributes'].get('strings') or {}
 if got!=f['new']: raise SystemExit('readback mismatch row '+str(f['row']))
 confirmed.append({**f,'readback':got,'status':'readback-confirmed'})
(P/'review-batch-010-readback.json').write_text(json.dumps({'confirmed':confirmed},ensure_ascii=False,indent=2)+'\n')
print('submitted and readback-confirmed',len(confirmed),'of',len(fixes),'changed proposals; proposals',len(proposals))
