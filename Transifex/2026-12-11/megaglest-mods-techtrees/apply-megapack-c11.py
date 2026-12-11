import concurrent.futures,json,time
from collections import defaultdict
from pathlib import Path
import requests
D=Path(__file__).parent;BASE='https://rest.api.transifex.com/'
T=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};BH={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
rows=json.loads((D/'live-rows.json').read_text());props=json.loads((D/'proposal-megapack-c11.json').read_text())
pairs={(k,s) for pair in props for k,s in [pair.split('\t',1)]};base=[r for r in rows if r['resource']=='megapack_c1.1 - not official version, with language corrections' and not r['translated']]
assert len(base)==184 and {(r['key'],r['source_forms'].get('other')) for r in base}==pairs
candidates=[r for r in rows if not r['translated'] and (r['key'],r['source_forms'].get('other')) in pairs]
assert len(candidates)==185 and all(r['translation_id'] for r in candidates)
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
  x=request(u,p);d=x.json();out.extend(d['data']);u=d.get('links',{}).get('next');p={}
 return out
rids=sorted({r['resource_id'] for r in candidates});live={}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for group in pool.map(get_all,rids):live.update({x['id']:x for x in group})
for r in candidates:
 current=live.get(r['translation_id'])
 if not current:raise RuntimeError('missing '+r['translation_id'])
 attrs=current['attributes']
 if attrs.get('reviewed') or any((attrs.get('strings') or {}).values()):raise RuntimeError('refusing non-empty/reviewed '+r['translation_id'])
 if current['relationships']['resource_string']['data']['id']!=r['source_id']:raise RuntimeError('source ID changed')
byres=defaultdict(list)
for r in candidates:byres[r['resource_id']].append(r)
batches=[(rid,group[n:n+50]) for rid,group in byres.items() for n in range(0,len(group),50)]
for i,(rid,group) in enumerate(batches,1):
 body={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':props[r['key']+'\t'+r['source_forms']['other']]}}} for r in group]}
 request(BASE+'resource_translations',method='patch',jsondata=body)
 if i%5==0 or i==len(batches):print(f'batch {i}/{len(batches)} ({sum(len(g) for _,g in batches[:i])}/{len(candidates)})',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for group in pool.map(get_all,rids):live.update({x['id']:x for x in group})
receipt=[]
for r in candidates:
 tr=live[r['translation_id']];actual=(tr['attributes'].get('strings') or {}).get('other');want=props[r['key']+'\t'+r['source_forms']['other']]
 if actual!=want:raise RuntimeError(f'readback mismatch: {r["translation_id"]} {actual!r} != {want!r}')
 receipt.append({'translation_id':r['translation_id'],'resource_id':r['resource_id'],'resource':r['resource'],'key':r['key'],'source':r['source_forms']['other'],'target':actual,'reviewed':tr['attributes'].get('reviewed')})
for r in rows:
 if r['translation_id'] in {x['translation_id'] for x in receipt}:
  r['target_forms']={'other':next(x['target'] for x in receipt if x['translation_id']==r['translation_id'])};r['translated']=True
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'apply-megapack-c11-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'updated':len(receipt),'resources':len(rids),'batches':len(batches),'readback_exact':True},ensure_ascii=False))
