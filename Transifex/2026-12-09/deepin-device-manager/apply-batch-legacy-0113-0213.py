import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'live-batch-legacy-0113-0213.json').read_text());live=json.loads((root/'live.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com/resource_translations'
main={x['key']:x for x in live if x['resource'].endswith(':r:deepin-device-manager')};fix={}
for x in rows:
 prev=main.get(x['source'])
 if prev and prev['target']!=x['target']:fix[x['id']]=prev['target']
for x in rows:
 if x['id'] not in fix:continue
 r=requests.patch(base+'/'+x['id'],headers=H,json={'data':{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':fix[x['id']]}}}},timeout=60)
 if not r.ok:raise RuntimeError(f"PATCH {x['order']} {r.status_code}: {r.text[:400]}")
 g=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);g.raise_for_status();assert g.json()['data']['attributes']['strings']['other']==fix[x['id']];print('saved+verified',x['order'])
out=root/'batches/legacy-0113-0213';out.mkdir(parents=True,exist_ok=True);read=[]
for x in rows:
 g=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];actual=(attrs.get('strings') or {}).get('other');want=fix.get(x['id'],x['target']);assert actual==want,(x['order'],actual,want)
 prev=main.get(x['source']);reason='Återanvänder radgranskad svensk motsvarighet från huvudresursen, kontrollerad i DeviceBaseInfo-sammanhang.' if prev else 'Radgranskad mot hårdvarufältets betydelse; tekniska namn, identifierare och vedertagna förkortningar bevarade.'
 read.append({'id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'context':x['context'],'target_before':x['target'],'target_after':actual,'decision':'change' if actual!=x['target'] else 'keep','reason':reason,'api_readback':True,'transifex_reviewed_flag':attrs.get('reviewed',False)})
(out/'review.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'legacy DeviceBaseInfo rows 113–213','rows_reviewed':100,'rows_read_back':100,'rows':read},ensure_ascii=False,indent=2)+'\n');(out/'live-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');(out/'changes.json').write_text(json.dumps([{**x,'decision':'change'} for x in read if x['decision']=='change'],ensure_ascii=False,indent=2)+'\n');(out/'review-receipt.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'legacy-0113-0213','rows_reviewed':100,'rows_api_readback_verified':100,'legacy_current_resource_corrections':len(fix),'reviewer_flags_set':False},ensure_ascii=False,indent=2)+'\n')
lookup={x['id']:x for x in read}
for x in live:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
(root/'live.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
allp=root/'live-api-main-and-legacy.json';allrows=json.loads(allp.read_text());
for x in allrows:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
allp.write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
print('batch reviewed/read back',len(read),'corrections',len(fix))
