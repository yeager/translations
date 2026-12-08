import json,time,requests,concurrent.futures
from pathlib import Path
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.load(open(D/'payload.json'))
def req(r,method,payload=None):
 url='https://rest.api.transifex.com/resource_translations/'+r['id']
 for n in range(10):
  try:
   x=requests.patch(url,headers=H,json=payload,timeout=(8,30)) if method=='PATCH' else requests.get(url,headers=H,timeout=(8,30))
   if x.status_code==429:
    time.sleep(float(x.headers.get('Retry-After',min(2+n*2,20))));continue
   x.raise_for_status()
   if method=='GET':
    a=x.json()['data']['attributes'];return {'id':r['id'],'translation':a['strings'].get('other'),'reviewed':a.get('reviewed')}
   return r['id']
  except requests.RequestException:
   if n==9: raise
   time.sleep(min(2+n*2,20))
def mark(r):
 p={'data':{'id':r['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
 return req(r,'PATCH',p)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,_ in enumerate(ex.map(mark,rows),1):
  if i%25==0:print('marked',i,'/',len(rows),flush=True)
final=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for i,x in enumerate(ex.map(lambda r:req(r,'GET'),rows),1):
  final.append(x)
  if i%25==0:print('verified',i,'/',len(rows),flush=True)
for r,x in zip(rows,final):
 if x['translation']!=r['target'] or x['reviewed'] is not True:raise RuntimeError('Final mismatch '+r['id']+repr(x))
(D/'readback.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
print('Verified and reviewed',len(rows),'translations')
