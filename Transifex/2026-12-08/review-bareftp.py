import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=D/'bareftp-unreviewed-before.json';rows=json.loads(p.read_text())
fix={
'Syncronized browsing':'Synkroniserad bläddring',
"Translate empty user to 'anonymous'":'Ersätt tomt användarnamn med ”anonymous”',
'Syncronized browsing disabled':'Synkroniserad bläddring inaktiverad',
'Syncronized browsing enabled':'Synkroniserad bläddring aktiverad',
'Use email as anonymous password':'Använd e-postadressen som lösenord för anonym inloggning',
}
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
changes=[]
for x in rows:
 target=fix.get(x['source'],x['translation'])
 changes.append({**x,'target':target,'disposition':'corrected' if target!=x['translation'] else 'retained'})
updates=[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in changes if x['target']!=x['translation']]
if updates:
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':updates},timeout=90);r.raise_for_status()
for x in changes:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);r.raise_for_status();d=r.json()['data'];x['readback']=(d['attributes'].get('strings')or{}).get('other');x['reviewed_after_translation']=d['attributes'].get('reviewed')
 if x['readback']!=x['target']:raise RuntimeError('translation readback mismatch '+x['id'])
(D/'bareftp-review-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Corrected',sum(x['disposition']=='corrected' for x in changes),'of',len(changes),'unreviewed rows; exact readback confirmed')
# Mark only the six manually reviewed strings in Transifex. Preserve the existing text.
status=[{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in changes]
r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':status},timeout=90)
print('REVIEW FLAG STATUS',r.status_code)
if not r.ok:
 try:print(r.json())
 except:print(r.text[:500])
else:
 for x in changes:
  q=requests.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status();x['reviewed_after_flag']=q.json()['data']['attributes'].get('reviewed')
  if x['reviewed_after_flag'] is not True:raise RuntimeError('review flag not set '+x['id'])
 (D/'bareftp-review-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
 print('Reviewed flags exact readback',len(changes))
