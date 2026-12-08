import json, concurrent.futures, requests
from pathlib import Path
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.load(open(D/'payload.json'))
def url(r): return 'https://rest.api.transifex.com/resource_translations/'+r['id']
def patch_translation(r):
 p={'data':{'id':r['id'],'type':'resource_translations','attributes':{'strings':{'other':r['target']}}}}
 x=requests.patch(url(r),headers=H,json=p,timeout=(8,30));x.raise_for_status();return r['id'],x.status_code
def get(r):
 x=requests.get(url(r),headers=H,timeout=(8,30));x.raise_for_status();d=x.json()['data'];return {'id':r['id'],'translation':d['attributes']['strings'].get('other'),'reviewed':d['attributes'].get('reviewed')}
def patch_review(r):
 p={'data':{'id':r['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
 x=requests.patch(url(r),headers=H,json=p,timeout=(8,30));x.raise_for_status();return r['id'],x.status_code
def batch(fn, items):
 out=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
  fs=[ex.submit(fn,x) for x in items]
  for n,f in enumerate(concurrent.futures.as_completed(fs),1):
   out.append(f.result())
   if n%25==0: print(fn.__name__,n,'/',len(items),flush=True)
 return out
batch(patch_translation,rows)
read=[get(r) for r in rows] if False else batch(get,rows)
lookup={x['id']:x for x in read}
for r in rows:
 if lookup[r['id']]['translation']!=r['target']: raise RuntimeError('Text readback mismatch '+r['id'])
batch(patch_review,rows)
final=batch(get,rows)
for r in rows:
 x=next(x for x in final if x['id']==r['id'])
 if x['translation']!=r['target'] or x['reviewed'] is not True: raise RuntimeError('Final mismatch '+r['id'])
(D/'readback.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
print('Verified and reviewed',len(rows),'translations')
