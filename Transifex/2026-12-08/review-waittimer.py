import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'waittimer-before.json').read_text())
fix={'Choose a time to wait!':'Välj hur länge du vill vänta!'}
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
receipt=[]
for x in rows:
 y={**x,'target':fix.get(x['source'],x['translation']),'disposition':'corrected' if fix.get(x['source'],x['translation'])!=x['translation'] else 'retained'}
 receipt.append(y)
updates=[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in receipt if x['target']!=x['translation']]
if updates:
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':updates},timeout=90);r.raise_for_status()
for x in receipt:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);r.raise_for_status();d=r.json()['data'];x['readback']=(d['attributes'].get('strings')or{}).get('other')
 if x['readback']!=x['target']:raise RuntimeError('translation readback mismatch '+x['id'])
status=[{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in receipt]
r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':status},timeout=90);r.raise_for_status()
for x in receipt:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);r.raise_for_status();x['reviewed_after_flag']=r.json()['data']['attributes'].get('reviewed')
 if x['reviewed_after_flag'] is not True:raise RuntimeError('review flag not set '+x['id'])
(D/'waittimer-review-readback.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(receipt),'corrected',len(updates),'exact API readback and reviewed flags confirmed')
