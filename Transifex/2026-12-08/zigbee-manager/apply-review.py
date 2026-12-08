import json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
rows=json.loads((D/'before.json').read_text()); fixes={x['id']:x for x in json.loads((D/'review-proposal.json').read_text())}
payload=[]
for x in rows:
 a={'reviewed':True}
 if x['id'] in fixes:a['strings']={'other':fixes[x['id']]['target']}
 payload.append({'id':x['id'],'type':'resource_translations','attributes':a})
r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':payload},timeout=120)
r.raise_for_status()
(D/'write-response.json').write_text(json.dumps(r.json(),ensure_ascii=False,indent=2)+'\n')
print('PATCH accepted',len(payload),'review flags;',len(fixes),'translation edits')
