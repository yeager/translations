import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text()); proposals=json.loads((D/'proposal-lord-of-the-land.json').read_text())
fixes={r['translation_id']:({'other':r['source_forms'].get('other','')},{'other':proposals[r['source_forms'].get('other','')]}) for r in rows if r['resource'].strip()=='Lord of the Land' and not r['translated']}
if len(fixes)!=61: raise SystemExit(f'Expected 61 blank rows, found {len(fixes)}')
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com/resource_translations';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
def get_current(tid):
 r=requests.get(base+'/'+tid,headers=headers,timeout=60);r.raise_for_status();return r.json()['data']['attributes']
with ThreadPoolExecutor(max_workers=8) as pool: live=list(pool.map(get_current,fixes))
for (tid,(src,new)),attrs in zip(fixes.items(),live):
 if attrs.get('reviewed') or (attrs.get('strings') or {}) not in ({},{'other':''}):raise SystemExit('Live state changed or protected '+tid)
with requests.Session() as s:
 s.headers.update(headers);s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
 items=list(fixes.items())
 for start in range(0,len(items),50):
  batch=items[start:start+50];data=[{'id':tid,'type':'resource_translations','attributes':{'strings':new}} for tid,(src,new) in batch]
  r=s.patch(base,json={'data':data},timeout=120);r.raise_for_status()
 s.headers.pop('Content-Type',None)
def readback(item):
 tid,(src,new)=item;r=requests.get(base+'/'+tid,headers=headers,timeout=60);r.raise_for_status();return tid,src,new,r.json()['data']['attributes'].get('strings') or {}
with ThreadPoolExecutor(max_workers=10) as pool: actuals=list(pool.map(readback,fixes.items()))
by={r['translation_id']:r for r in rows};receipt=[]
for tid,src,new,actual in actuals:
 if actual!=new:raise SystemExit('Readback mismatch '+tid)
 by[tid]['target_forms']=actual;by[tid]['translated']=True
 receipt.append({'translation_id':tid,'source':src,'after':actual,'readback_verified':True})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'lord-of-the-land-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
