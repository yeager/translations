import json,requests
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.headers.update(H)
rows=json.loads((D/'twofactor_totp-targets.json').read_text()); writes=[]
for x in rows:
 payload={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 r=s.patch('https://rest.api.transifex.com/resource_translations/'+x['id'],json=payload,timeout=60); r.raise_for_status(); writes.append(r.json())
(D/'api-write-response.json').write_text(json.dumps({'data':writes},ensure_ascii=False,indent=2)+'\n')
reads=[]
for x in rows:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=60);r.raise_for_status(); item=r.json()['data']; actual=item['attributes'].get('strings',{}).get('other'); assert actual==x['target'],(x['id'],actual,x['target']); reads.append({'id':x['id'],'target':actual,'reviewed':item['attributes'].get('reviewed'),'proofread':item['attributes'].get('proofread')})
assert len(reads)==len(rows)
(D/'api-readback.json').write_text(json.dumps({'verified':len(reads),'rows':reads},ensure_ascii=False,indent=2)+'\n')
print('Updated and read back',len(reads),'rows. reviewed flags:',{x['reviewed'] for x in reads},'proofread flags:',{x['proofread'] for x in reads})
