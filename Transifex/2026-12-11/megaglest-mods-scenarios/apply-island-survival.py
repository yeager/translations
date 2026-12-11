import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text()); proposals=json.loads((D/'proposal-island-survival.json').read_text())
fixes={r['translation_id']:({'other':r['source_forms'].get('other','')},{'other':proposals[r['source_forms'].get('other','')]}) for r in rows if r['resource']=='island_survival' and not r['translated']}
if len(fixes)!=137: raise SystemExit(f'Expected 137 blank rows, found {len(fixes)}')
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations'
for tid,(src,new) in fixes.items():
 if not all(new.values()):raise SystemExit('Empty proposal '+tid)
 live=s.get(base+'/'+tid,timeout=60);live.raise_for_status();attrs=live.json()['data']['attributes']
 if attrs.get('reviewed') or (attrs.get('strings') or {}) not in ({},{'other':''}):raise SystemExit('State changed or protected '+tid)
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
items=list(fixes.items())
for start in range(0,len(items),50):
 batch=items[start:start+50]
 data=[{'id':tid,'type':'resource_translations','attributes':{'strings':new}} for tid,(src,new) in batch]
 response=s.patch(base,json={'data':data},timeout=120);response.raise_for_status()
s.headers.pop('Content-Type',None)
by={r['translation_id']:r for r in rows};receipt=[]
for tid,(src,new) in fixes.items():
 live=s.get(base+'/'+tid,timeout=60);live.raise_for_status();actual=live.json()['data']['attributes'].get('strings') or {}
 if actual!=new:raise SystemExit('Readback mismatch '+tid)
 by[tid]['target_forms']=actual;by[tid]['translated']=True
 receipt.append({'translation_id':tid,'source':src,'after':actual,'readback_verified':True})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'island-survival-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
