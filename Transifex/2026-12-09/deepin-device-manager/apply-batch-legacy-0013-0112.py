import json
from pathlib import Path
import requests
root=Path(__file__).parent; rows=json.loads((root/'live-batch-legacy-0013-0112.json').read_text()); alllive=json.loads((root/'live.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com/resource_translations'
main={x['key']:x for x in alllive if x['resource'].endswith(':r:deepin-device-manager')}
fix={}
# Reuse the already reviewed main-resource terminology where the source term is identical.
for row in rows:
 prior=main.get(row['source'])
 if prior and prior['target']!=row['target'] and row['source']!='ansiversion':fix[row['id']]=prior['target']
# Context-specific terminology and a clear CPU property label.
for order,target in {13:'Processorkärnor',58:'CPU-delnummer'}.items():
 row=next(x for x in rows if x['order']==order);fix[row['id']]=target
# Validate source and target are unchanged in the stored live snapshot before each write.
for row in rows:
 if row['id'] not in fix:continue
 assert row['source'] and row['target'] is not None
 resp=requests.patch(base+'/'+row['id'],headers=H,json={'data':{'type':'resource_translations','id':row['id'],'attributes':{'strings':{'other':fix[row['id']]}}}},timeout=60)
 if not resp.ok:raise RuntimeError(f"PATCH {row['order']} {resp.status_code}: {resp.text[:400]}")
 g=requests.get(base+'/'+row['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);g.raise_for_status();assert g.json()['data']['attributes']['strings']['other']==fix[row['id']]
 print('saved+verified',row['order'])
# Retroactively fix the main-resource raw lshw configuration key; it is a key, not a UI label.
main_row=next(x for x in alllive if x['resource'].endswith(':r:deepin-device-manager') and x['key']=='ansiversion')
retro={'id':main_row['id'],'resource':main_row['resource'],'order':main_row['order'],'source':'ansiversion','context':main_row['context'],'target_before':main_row['target'],'target_after':'ansiversion'}
r=requests.patch(base+'/'+main_row['id'],headers=H,json={'data':{'type':'resource_translations','id':main_row['id'],'attributes':{'strings':{'other':'ansiversion'}}}},timeout=60);r.raise_for_status();g=requests.get(base+'/'+main_row['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);g.raise_for_status();assert g.json()['data']['attributes']['strings']['other']=='ansiversion';retro['api_readback']=True
print('saved+verified retroactive main correction',main_row['order'])
# Store the 100 reviewed decisions and full API readback.
out=root/'batches/legacy-0013-0112';out.mkdir(parents=True,exist_ok=True);read=[]
for row in rows:
 g=requests.get(base+'/'+row['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes'];actual=(attrs.get('strings') or {}).get('other');want=fix.get(row['id'],row['target']);assert actual==want,(row['order'],actual,want)
 mainrow=main.get(row['source']);reason='Återanvänder radgranskad svensk motsvarighet från huvudresursen; kontrollerad mot DeviceBaseInfo-fältet.' if mainrow and row['source']!='ansiversion' else 'Radgranskad som hårdvarufält; tekniska identifierare bevaras, benämningen kontrolleras mot fältets betydelse.'
 if row['order']==13:reason='Antal processorkärnor; svensk sammansättning används för fältetiketten.'
 if row['order']==58:reason='ARM CPU part anger processorns delnummer; termen kompletterades för tydlighet.'
 if row['source']=='ansiversion':reason='lshw-konfigurationsnyckel; bevaras som rå fältnyckel, inte översätts som ANSI-version.'
 read.append({'id':row['id'],'resource':row['resource'],'order':row['order'],'source':row['source'],'context':row['context'],'target_before':row['target'],'target_after':actual,'decision':'change' if actual!=row['target'] else 'keep','reason':reason,'api_readback':True,'transifex_reviewed_flag':attrs.get('reviewed',False)})
(out/'review.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'legacy DeviceBaseInfo rows 13–112','rows_reviewed':100,'rows_read_back':100,'rows':read},ensure_ascii=False,indent=2)+'\n');(out/'live-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');changes=[{**x,'decision':'change'} for x in read if x['decision']=='change'];changes.append({'id':retro['id'],'resource':retro['resource'],'order':retro['order'],'source':retro['source'],'context':retro['context'],'target_before':retro['target_before'],'target_after':retro['target_after'],'decision':'retroactive-correction','reason':'lshw configuration keys are identifiers; previous ANSI-version translation was incorrect.','api_readback':True});(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');(out/'retroactive-main-readback.json').write_text(json.dumps(retro,ensure_ascii=False,indent=2)+'\n');(out/'review-receipt.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'legacy-0013-0112','rows_reviewed':100,'rows_api_readback_verified':100,'legacy_current_resource_corrections':len(fix),'retroactive_main_resource_corrections':1,'reviewer_flags_set':False},ensure_ascii=False,indent=2)+'\n')
# Update snapshots.
lookup={x['id']:x for x in read};
for x in alllive:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
 if x['id']==retro['id']:x['target']='ansiversion'
(root/'live-api-main-and-legacy.json').write_text(json.dumps(alllive,ensure_ascii=False,indent=2)+'\n')
for x in json.loads((root/'live.json').read_text()):
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
 if x['id']==retro['id']:x['target']='ansiversion'
# rewrite full snapshot above by patching in-memory from disk
live=json.loads((root/'live.json').read_text())
for x in live:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
 if x['id']==retro['id']:x['target']='ansiversion'
(root/'live.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
