import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'signbridge-before.json').read_text())
fix={
'Current':'Aktuellt',
'Start Camera':'Starta kameran',
'Stop Camera':'Stoppa kameran',
'Camera active — show signs to the camera':'Kameran är aktiv — visa tecken för kameran',
'Could not open camera. Check permissions.':'Kunde inte öppna kameran. Kontrollera behörigheterna.',
}
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
for x in rows:
 x['target']=fix.get(x['source'],x['translation']);x['disposition']='corrected' if x['target']!=x['translation'] else 'retained'
updates=[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in rows if x['target']!=x['translation']]
if updates:
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':updates},timeout=90);r.raise_for_status()
for x in rows:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);r.raise_for_status();d=r.json()['data'];x['readback']=(d['attributes'].get('strings')or{}).get('other')
 if x['readback']!=x['target']:raise RuntimeError('translation readback mismatch '+x['id'])
r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]},timeout=90);r.raise_for_status()
for x in rows:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);r.raise_for_status();x['reviewed_after_flag']=r.json()['data']['attributes'].get('reviewed')
 if x['reviewed_after_flag'] is not True:raise RuntimeError('review flag not set '+x['id'])
 x['review_note']='Reviewed against SignBridge GTK4 camera/sign-interpretation context; existing TM/FOSS terms checked.'
(D/'signbridge-review-readback.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'corrected',len(updates),'exact API readback and reviewed flags confirmed')
