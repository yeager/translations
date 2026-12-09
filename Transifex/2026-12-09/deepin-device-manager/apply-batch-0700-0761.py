import json
from pathlib import Path
import requests
root=Path(__file__).parent; rows=json.loads((root/'live-batch-0700-0761.json').read_text()); allrows=json.loads((root/'live-api-main-and-legacy-batch-0700-0761.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com/resource_translations'
fix={705:'Försök igen eller skicka återkoppling till oss'}; byid={x['id']:x for x in allrows}
for order,target in fix.items():
 x=next(r for r in rows if r['order']==order);cur=byid[x['id']];assert cur['source']==x['source'] and cur['target']==x['target']
 resp=requests.patch(base+'/'+x['id'],headers=H,json={'data':{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':target}}}},timeout=60)
 if not resp.ok:raise RuntimeError(resp.text[:500])
 got=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);got.raise_for_status();assert got.json()['data']['attributes']['strings']['other']==target
out=root/'batches/0700-0761';out.mkdir(parents=True,exist_ok=True);read=[]
for x in rows:
 d=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);d.raise_for_status();attr=d.json()['data']['attributes'];actual=(attr.get('strings') or {}).get('other');exp=fix.get(x['order'],x['target']);assert actual==exp,(x['order'],actual,exp)
 reason='Interpunktion och uppmaning kontrollerade i återkopplingsflödet.' if x['order']==705 else 'Radgranskad i sammanhang; betydelse, svensk idiomatik, terminologi, platshållare och interpunktion kontrollerade.'
 read.append({'id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'context':x.get('context',''),'target_before':x['target'],'target_after':actual,'decision':'change' if actual!=x['target'] else 'keep','reason':reason,'api_readback':True,'transifex_reviewed_flag':attr.get('reviewed',False)})
(out/'review.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'main-resource order 700–761','rows_reviewed':len(read),'rows_read_back':len(read),'rows':read},ensure_ascii=False,indent=2)+'\n')
(out/'live-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');(out/'changes.json').write_text(json.dumps([{**x,'decision':'change'} for x in read if x['decision']=='change'],ensure_ascii=False,indent=2)+'\n');(out/'review-receipt.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'700–761','rows_reviewed':len(read),'rows_api_readback_verified':len(read),'current_resource_corrections':1,'reviewer_flags_set':False},ensure_ascii=False,indent=2)+'\n')
# update live snapshots
for fname in ['live.json','live-api-main-and-legacy.json']:
 p=root/fname;data=json.loads(p.read_text()); lookup={x['id']:x for x in read}
 for x in data:
  if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
 p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('batch reviewed/read back',len(read),'changes',len(fix))
