import json
from collections import defaultdict
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
fixes=json.loads((D/'review-proposal.json').read_text());groups=defaultdict(list)
for x in fixes:groups[x['resource']].append(x)
results=[]
for resource,items in groups.items():
 payload=[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in items]
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':payload},timeout=120)
 results.append({'resource':resource,'status':r.status_code,'count':len(items),'body':r.json() if r.content else None})
 (D/'write-response.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 r.raise_for_status()
print('PATCH accepted',sum(x['count'] for x in results),'translation edits across',len(results),'resources')
