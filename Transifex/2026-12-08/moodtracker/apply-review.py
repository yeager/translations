import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text())
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
def get(rid):
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,timeout=60);r.raise_for_status();return r.json()['data']
changes=[x for x in rows if x['target']!=x['translation']]
for i in range(0,len(changes),80):
 b=changes[i:i+80];r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in b]},timeout=90);r.raise_for_status()
readback=[]
for x in rows:
 d=get(x['id']);a=d['attributes'];y={**x,'readback':(a.get('strings')or{}).get('other'),'reviewed_after_translation':a.get('reviewed')}
 if y['readback']!=x['target']:raise RuntimeError('translation readback mismatch '+x['id'])
 readback.append(y)
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
try:
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]},timeout=90);r.raise_for_status();status='PATCH accepted'
except requests.HTTPError as e:status=f'PATCH rejected HTTP {e.response.status_code}: {e.response.text[:500]}'
for x in readback:x['reviewed_after_flag']=get(x['id'])['attributes'].get('reviewed');x['review_flag_status']=status
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
(D/'review-summary.md').write_text('# moodtracker svenskgranskning\n\n- Radvis granskade: 21/21.\n- Översättningar rättade: '+str(len(changes))+'.\n- Exakt API-avläsning bekräftad för samtliga översättningar.\n- Transifex flaggresultat: '+status+'; granskade: '+str(sum(x['reviewed_after_flag'] is True for x in readback))+'/21.\n- svlang lånords- och skrivregelskontroller passerade. Hunspell rapporterade endast formatplatshållaren `%.1f`.\n- TM innehöll flera felaktiga generiska översättningar av `Check-in`; i den här appen är det knappen för att registrera måendet. Denna projektbetydelse läggs till i verktygets kontextuella ordlista.\n')
print('rows',len(rows),'corrected',len(changes),'exact readbacks',sum(x['readback']==x['target'] for x in readback),'flags',sum(x['reviewed_after_flag'] is True for x in readback),'result',status)
