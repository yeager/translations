import json,time
from pathlib import Path
import requests
root=Path(__file__).parent;live=json.loads((root/'live.json').read_text());groups={}
for x in live:groups.setdefault((x.get('key',''),x.get('context') or ''),[]).append(x)
fix=[]
for key,arr in groups.items():
 if len(arr)<2:continue
 main=next((x for x in arr if x['resource'].endswith(':r:deepin-device-manager')),None)
 if main is None:continue
 for x in arr:
  if x['target']!=main['target']:fix.append({'id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['key'],'context':x.get('context') or '', 'target_before':x['target'],'target_after':main['target'],'decision':'sync-reviewed-duplicate','reason':'Exakt samma källa och kontext; huvudresursens radgranskade mål är kanoniskt.'})
print('candidate exact duplicates',len(fix))
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com/resource_translations'
def get(tid):
 for n in range(5):
  try:
   r=requests.get(base+'/'+tid,headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=(20,90));r.raise_for_status();return r.json()['data']
  except requests.RequestException:
   if n==4:raise
   time.sleep(2**n)
def patch(tid,target):
 payload={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':{'other':target}}}}
 for n in range(5):
  try:
   r=requests.patch(base+'/'+tid,headers=H,json=payload,timeout=(20,90));r.raise_for_status();return
  except requests.RequestException:
   now=get(tid);actual=(now.get('attributes',{}).get('strings') or {}).get('other')
   if actual==target:return
   if n==4:raise
   time.sleep(2**n)
for x in fix:
 cur=get(x['id']);actual=(cur.get('attributes',{}).get('strings') or {}).get('other')
 if actual!=x['target_after']:
  assert actual==x['target_before'],(x['id'],actual,x['target_before'])
  patch(x['id'],x['target_after'])
 cur=get(x['id']);actual=(cur.get('attributes',{}).get('strings') or {}).get('other');assert actual==x['target_after'];x['api_readback']=True
 print('readback',x['source'],repr(actual))
(root/'exact-duplicate-reconciliation.json').write_text(json.dumps({'project':'Deepin Device Manager','rows':fix,'verified':len(fix)},ensure_ascii=False,indent=2)+'\n')
# Update snapshots.
by={x['id']:x for x in fix}
for x in live:
 if x['id'] in by:x['target']=by[x['id']]['target_after']
(root/'live.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
p=root/'live-api-main-and-legacy.json';allrows=json.loads(p.read_text())
for x in allrows:
 if x['id'] in by:x['target']=by[x['id']]['target_after']
p.write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
