import json,concurrent.futures
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((D/'proposal.json').read_text())
def url(x):return 'https://rest.api.transifex.com/resource_translations/'+x['id']
def patch(x):
 p={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 r=requests.patch(url(x),headers=H,json=p,timeout=45);r.raise_for_status();return r.status_code
def get(x):
 r=requests.get(url(x),headers=H,timeout=45);r.raise_for_status();a=r.json()['data']['attributes'];return {'id':x['id'],'strings':a.get('strings',{}),'reviewed':a.get('reviewed')}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for i,_ in enumerate(ex.map(patch,rows),1):
  if i%20==0:print('updated',i,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex: read=list(ex.map(get,rows))
lookup={x['id']:x for x in read}
for x in rows:
 if lookup[x['id']]['strings'].get('other')!=x['target']:raise RuntimeError('readback mismatch: '+x['id'])
(D/'readback-changes.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex: allread=list(ex.map(get,json.loads((D/'before.json').read_text())))
(D/'after.json').write_text(json.dumps(allread,ensure_ascii=False,indent=2)+'\n')
print('exact readback verified',len(rows))
# Test reviewer permission only once. If denied, stop rather than repeat.
p={'data':{'id':rows[0]['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
r=requests.patch(url(rows[0]),headers=H,json=p,timeout=45)
(D/'review-flag-attempt.json').write_text(json.dumps({'status':r.status_code,'body':r.text[:1500]},ensure_ascii=False,indent=2)+'\n')
print('review flag probe',r.status_code)
if r.ok:
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:list(ex.map(lambda x: requests.patch(url(x),headers=H,json={'data':{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}}},timeout=45).raise_for_status(),rows[1:]))
 with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex: final=list(ex.map(get,rows))
 if not all(x['reviewed'] is True for x in final):raise RuntimeError('review flag readback mismatch')
 (D/'readback-changes.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
 print('review flag verified',len(rows))
