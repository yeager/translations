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
 batch=changes[i:i+80]
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in batch]},timeout=90)
 r.raise_for_status()
readback=[]
for x in rows:
 d=get(x['id']);a=d['attributes'];actual=(a.get('strings')or{}).get('other')
 y={**x,'readback':actual,'reviewed_after_translation':a.get('reviewed')}
 if actual!=x['target']:raise RuntimeError('translation readback mismatch '+x['id'])
 readback.append(y)
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
# One attempt to mark all manually reviewed rows on the server.
try:
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]},timeout=90)
 r.raise_for_status();flag_status='PATCH accepted'
except requests.HTTPError as e:
 flag_status=f'PATCH rejected HTTP {e.response.status_code}: {e.response.text[:500]}'
for x in readback:
 d=get(x['id']);x['reviewed_after_flag']=d['attributes'].get('reviewed')
 x['review_flag_status']=flag_status
(D/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
(D/'review-summary.md').write_text('# ANPR Viewer svenskgranskning\n\n- Radvis granskade: 61/61.\n- Översättningar rättade: '+str(len(changes))+'.\n- API-avläsning verifierade samtliga översättningar exakt.\n- Transifex flaggresultat: '+flag_status.replace('\n',' ')+'\n- Review-flagga bekräftad för: '+str(sum(x['reviewed_after_flag'] is True for x in readback))+'/61.\n- Verktyg: svlang engelska lånord och skrivregler passerade. Hunspell rapporterade endast namn, kommandon, protokoll och platshållare (inga felstavade svenska ord).\n- TM/terminologi: ANPR Viewer → ANPR-visare bekräftat som exakt termbankspost; formatplatshållare bevarade.\n')
print('rows',len(rows),'corrected',len(changes),'exact translation readbacks',sum(x['readback']==x['target'] for x in readback),'review flags',sum(x['reviewed_after_flag'] is True for x in readback),'flag_result',flag_status)
