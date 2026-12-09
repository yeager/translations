import json, re
from pathlib import Path
import requests
root=Path(__file__).parent
rows=json.loads((root/'live-batch-0600-0699.json').read_text())
allrows=json.loads((root/'live-api-main-and-legacy-batch-0600-0699.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
base='https://rest.api.transifex.com/resource_translations'
fix={
602:'Uppställning', # DIMM memory set
603:'Minnesbanksplats',
608:'Stöd för minnesdriftlägen',
610:'Modultillverkar-ID',
612:'Tillverkar-ID för styrenheten i minnesundersystemet',
614:'Icke-flyktig kapacitet',
615:'Flyktig kapacitet',
676:'%1 drivrutinsuppdateringar tillgängliga',
677:'Kontrollerad tid: %1',
681:'%1 drivrutiner installerades, %2 drivrutiner kunde inte installeras',
688:'Totalt antal drivrutiner: %1, varav %2 har säkerhetskopierats',
689:'Du har %1 drivrutiner som kan säkerhetskopieras, och vi rekommenderar att du gör det omgående',
693:'%1 drivrutiner säkerhetskopierades, %2 drivrutiner kunde inte säkerhetskopieras',
}
# Live preconditions: only modify entries if source and saved current target are unchanged.
byid={x['id']:x for x in allrows}
for order,target in fix.items():
 x=next(r for r in rows if r['order']==order); current=byid[x['id']]
 assert current['source']==x['source'] and current['target']==x['target'], (order,current)
 payload={'data':{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':target}}}}
 resp=requests.patch(base+'/'+x['id'],headers=H,json=payload,timeout=60)
 if not resp.ok: raise RuntimeError(f'PATCH {order} {resp.status_code}: {resp.text[:500]}')
 # Read each write back immediately.
 got=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60); got.raise_for_status()
 actual=(got.json()['data']['attributes'].get('strings') or {}).get('other')
 assert actual==target,(order,actual,target)
 print('saved+verified',order)
# Sync exact-source/context duplicates in the legacy resource.
duplicates=[]
for m in rows:
 if m['order'] not in fix: continue
 for old in allrows:
  if old['resource'].endswith(':r:b97583e592a1a4cda05b276b6f193e45') and old['source']==m['source'] and (old.get('context') or '')==(m.get('context') or '') and old['target']!=fix[m['order']]:
   payload={'data': {'type': 'resource_translations', 'id': old['id'], 'attributes': {'strings': {'other': fix[m['order']]}}}}
   resp=requests.patch(base+'/'+old['id'],headers=H,json=payload,timeout=60)
   if not resp.ok: raise RuntimeError(f'legacy PATCH {resp.status_code}: {resp.text[:500]}')
   got=requests.get(base+'/'+old['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60); got.raise_for_status()
   actual=(got.json()['data']['attributes'].get('strings') or {}).get('other')
   assert actual==fix[m['order']],(old['id'],actual)
   duplicates.append({'id':old['id'],'source':old['source'],'target_before':old['target'],'target_after':actual,'reviewed_source_order':m['order'],'api_readback':True})
   print('saved+verified legacy duplicate for',m['order'])
# Full live reread; preserve every target and mark each row reviewed locally.
readback=[]
for x in rows:
 got=requests.get(base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']},timeout=60); got.raise_for_status(); d=got.json()['data']; actual=(d['attributes'].get('strings') or {}).get('other')
 expected=fix.get(x['order'],x['target'])
 assert actual==expected,(x['order'],actual,expected)
 readback.append({'id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'context':x.get('context',''),'target_before':x['target'],'target_after':actual,'decision':'change' if actual!=x['target'] else 'keep','reason':'Term och betydelse kontrollerade i DIMM-, minnes- eller enhetsstatussammanhang.' if x['order']<670 else 'Gränssnittstext radgranskad; idiomatik, betydelse, plural och platshållare kontrollerade.','api_readback':True,'transifex_reviewed_flag':d['attributes'].get('reviewed',False)})
(root/'batches/0600-0699').mkdir(parents=True,exist_ok=True); out=root/'batches/0600-0699'
(out/'review.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'main-resource order 600–699','rows_reviewed':len(readback),'rows_read_back':len(readback),'rows':readback},ensure_ascii=False,indent=2)+'\n')
changes=[{**r,'decision':'change'} for r in readback if r['target_before']!=r['target_after']]
changes += [{'id':d['id'],'resource':'legacy','source':d['source'],'target_before':d['target_before'],'target_after':d['target_after'],'decision':'sync-reviewed-duplicate','api_readback':True} for d in duplicates]
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(out/'live-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
(out/'legacy-duplicates.json').write_text(json.dumps(duplicates,ensure_ascii=False,indent=2)+'\n')
# Full API snapshot replacement preserving all other resource data.
updated=[]
for x in allrows:
 if x['resource'].endswith(':r:deepin-device-manager') and x.get('order') is not None and 600<=x['order']<700:
  row=next(r for r in readback if r['id']==x['id']); x['target']=row['target_after']
 if x['id'] in {d['id'] for d in duplicates}:
  x['target']=next(d['target_after'] for d in duplicates if d['id']==x['id'])
 updated.append(x)
(root/'live-api-main-and-legacy.json').write_text(json.dumps(updated,ensure_ascii=False,indent=2)+'\n')
# Update only main-resource rows in the canonical live snapshot.
live=json.loads((root/'live.json').read_text()); idx={r['id']:r for r in readback}
for x in live:
 if x['id'] in idx: x['target']=idx[x['id']]['target_after']
(root/'live.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
print('batch complete',len(readback),'reviewed',len(changes),'changes incl legacy duplicates',len(duplicates))
