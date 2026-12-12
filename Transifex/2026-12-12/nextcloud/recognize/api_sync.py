import json,requests
from pathlib import Path
D=Path(__file__).parent;T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((D/'recognize-targets.json').read_text());writes=[]
for x in rows:
 p={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 r=s.patch('https://rest.api.transifex.com/resource_translations/'+x['id'],json=p,timeout=90);r.raise_for_status();writes.append(r.json())
(D/'api-write-response.json').write_text(json.dumps({'data':writes},ensure_ascii=False,indent=2)+'\n')
reads=[]
for x in rows:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=60);r.raise_for_status();z=r.json()['data'];a=z['attributes'];v=(a.get('strings')or{}).get('other');assert v==x['target'],(x['id'],v);assert a.get('reviewed') is False and a.get('proofread') is False, (x['id'],a.get('reviewed'),a.get('proofread'));reads.append({'id':x['id'],'target':v,'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
(D/'api-readback.json').write_text(json.dumps({'verified':len(reads),'rows':reads},ensure_ascii=False,indent=2)+'\n');print('Patched and verified',len(reads),'rows; reviewer flags untouched/false')
