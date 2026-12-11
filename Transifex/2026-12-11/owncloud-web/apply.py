import concurrent.futures,json,time
from collections import defaultdict
from pathlib import Path
import requests
D=Path(__file__).parent;BASE='https://rest.api.transifex.com/'
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};BH={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
rows=json.loads((D/'live-rows.json').read_text());props={x['translation_id']:x for x in json.loads((D/'proposal.json').read_text())};candidates=[r for r in rows if r['translation_id'] in props]
assert len(candidates)==90 and all(not r['translated'] for r in candidates)
def request(url,params=None,method='get',jsondata=None):
 for attempt in range(6):
  try:
   x=requests.request(method,url,headers=BH if method=='patch' else H,params=params,json=jsondata,timeout=90 if method=='patch' else 60)
   if x.status_code in {429,500,502,503,504}:raise requests.HTTPError(f'retryable {x.status_code}',response=x)
   x.raise_for_status();return x
  except requests.RequestException:
   if attempt==5:raise
   time.sleep(min(2**attempt,30))
def get_all(rid):
 u=BASE+'resource_translations';p={'filter[resource]':rid,'filter[language]':'l:sv'};out=[]
 while u:
  x=request(u,p);d=x.json();out.extend(d['data']);u=d.get('links',{}).get('next');p=None
 return out
rids=sorted({r['resource_id'] for r in candidates});live={}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for group in pool.map(get_all,rids):live.update({x['id']:x for x in group})
for r in candidates:
 current=live.get(r['translation_id'])
 if not current:raise RuntimeError('missing '+r['translation_id'])
 a=current['attributes']
 if a.get('reviewed') or any((a.get('strings') or {}).values()):raise RuntimeError('refusing non-empty/reviewed '+r['translation_id'])
 if current['relationships']['resource_string']['data']['id']!=r['source_id']:raise RuntimeError('source ID changed')
byres=defaultdict(list)
for r in candidates:byres[r['resource_id']].append(r)
batches=[(rid,g[n:n+50]) for rid,g in byres.items() for n in range(0,len(g),50)]
for i,(rid,g) in enumerate(batches,1):
 body={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':props[r['translation_id']]['target_forms']}} for r in g]}
 request(BASE+'resource_translations',method='patch',jsondata=body)
 print(f'batch {i}/{len(batches)} ({sum(len(x) for _,x in batches[:i])}/{len(candidates)})',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for group in pool.map(get_all,rids):live.update({x['id']:x for x in group})
receipt=[]
for r in candidates:
 tr=live[r['translation_id']];a=tr['attributes'];actual=a.get('strings') or {};want=props[r['translation_id']]['target_forms']
 if actual!=want:raise RuntimeError(f'readback mismatch: {r["translation_id"]} {actual!r} != {want!r}')
 receipt.append({'translation_id':r['translation_id'],'resource_id':r['resource_id'],'resource':r['resource'],'key':r['key'],'source_forms':r['source_forms'],'target_forms':actual,'reviewed':a.get('reviewed')})
for r in rows:
 if r['translation_id'] in props:r['target_forms']=props[r['translation_id']]['target_forms'];r['translated']=True
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'readback.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':len(receipt),'resources':len(rids),'batches':len(batches),'readback_exact':True},ensure_ascii=False))
