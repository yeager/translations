import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
fixes=json.loads((D/'corrections-proposed.json').read_text(encoding='utf-8'))
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8')); rowmap={r['id']:r for r in rows}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
url='https://rest.api.transifex.com/resource_translations'; receipts=[]
for i,x in enumerate(fixes,1):
 r0=rowmap[x['id']]; old_forms=r0.get('target_forms',{}); strings={k:(x['new'] if v==x['old'] else v) for k,v in old_forms.items()}
 payload={'data':{'id':x['target_id'],'type':'resource_translations','attributes':{'strings':strings}}}
 rr=s.patch(url+'/'+x['target_id'],json=payload,timeout=60)
 if rr.status_code>=500:
  time.sleep(2); rr=s.patch(url+'/'+x['target_id'],json=payload,timeout=60)
 if not rr.ok: raise RuntimeError(f"API PATCH {i} {rr.status_code}: {rr.text[:1000]}")
 receipts.append({'number':i,'id':x['id'],'status':rr.status_code,'response':rr.json()})
 print(i,'/',len(fixes),rr.status_code)
(D/'corrections-api-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2))
all_data=[]; u=url; params={'filter[resource]':'o:librepcb:p:librepcb-application:r:librepcb','filter[language]':'l:sv'}
while u:
 rr=s.get(u,params=params if '?' not in u else None,timeout=60); rr.raise_for_status(); d=rr.json(); all_data.extend(d.get('data',[])); u=d.get('links',{}).get('next'); params=None
actual={x['id']:x.get('attributes',{}).get('strings',{}).get('other','') for x in all_data}
readback=[]
for x in fixes:
 val=actual.get(x['target_id']); readback.append({'id':x['id'],'source':x['source'],'old':x['old'],'expected':x['new'],'actual':val,'match':val==x['new']})
(D/'corrections-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2))
print('readback',sum(x['match'] for x in readback),'/',len(readback))
if not all(x['match'] for x in readback): raise SystemExit('API readback mismatch')
