import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
from collections import defaultdict
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text()); fix=json.loads((D/'review-corrections.json').read_text())
by={r['translation_id']:r for r in rows}; before={tid:by[tid]['target_forms']['other'] for tid in fix}
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com/resource_translations';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
def get(tid):
 r=requests.get(base+'/'+tid,headers=headers,timeout=60);r.raise_for_status();return r.json()['data']['attributes']
with ThreadPoolExecutor(max_workers=8) as pool: attrs=list(pool.map(get,fix))
for tid,a in zip(fix,attrs):
 if a.get('reviewed') or (a.get('strings') or {}).get('other')!=before[tid]:raise SystemExit('Live state changed/protected '+tid)
with requests.Session() as s:
 s.headers.update(headers);s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
 groups=defaultdict(list)
 for tid,value in fix.items():
  resource=tid.split(':s:',1)[0]
  groups[resource].append({'id':tid,'type':'resource_translations','attributes':{'strings':{'other':value}}})
 for payload in groups.values():
  r=s.patch(base,json={'data':payload},timeout=120);r.raise_for_status()
def read(tid):
 r=requests.get(base+'/'+tid,headers=headers,timeout=60);r.raise_for_status();return tid,r.json()['data']['attributes'].get('strings') or {}
with ThreadPoolExecutor(max_workers=8) as pool: actual=list(pool.map(read,fix))
receipt=[]
for tid,value in actual:
 want={'other':fix[tid]}
 if value!=want:raise SystemExit('Readback mismatch '+tid)
 by[tid]['target_forms']=value;receipt.append({'translation_id':tid,'before':{'other':before[tid]},'after':value,'readback_verified':True})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'review-correction-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
