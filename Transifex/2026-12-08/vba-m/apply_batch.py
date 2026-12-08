import concurrent.futures,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
TOKEN=next(s.split('=',1)[1].strip() for s in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if s.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
S=requests.Session()
def req(method,url,payload=None):
 for n in range(8):
  try:
   r=S.request(method,url,headers=H,json=payload,timeout=(8,30))
   if r.status_code==429:time.sleep(float(r.headers.get('Retry-After',min(2+n*2,30))));continue
   if r.status_code>=500:time.sleep(min(2+n*2,30));continue
   r.raise_for_status();return r
  except requests.RequestException:
   if n==7:raise
   time.sleep(min(2+n*2,30))
 raise RuntimeError('retry limit')
def get(x):
 a=req('GET','https://rest.api.transifex.com/resource_translations/'+x['id']).json()['data']['attributes']
 return a.get('strings',{}).get('other'),a.get('reviewed')
items=json.load(open(D/'batch-001-proposal.json'))
def apply(x):
 current,_=get(x)
 if current==x['target']:return {'row':x['row'],'state':'already-target','target':current}
 if current!=x['old']:return {'row':x['row'],'state':'conflict','current':current}
 body={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 req('PATCH','https://rest.api.transifex.com/resource_translations/'+x['id'],body)
 current,_=get(x)
 if current!=x['target']:raise RuntimeError('readback mismatch row '+str(x['row']))
 return {'row':x['row'],'state':'updated','target':current}
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,res in enumerate(ex.map(apply,items),1):
  if res['state']=='conflict':
   (D/'batch-001-conflict.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');raise RuntimeError('conflict row '+str(res['row']))
  results.append(res)
  if i%10==0:print('text writes/readback',i,'/',len(items),flush=True)
(D/'batch-001-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('saved text changes',sum(x['state']=='updated' for x in results),'already saved',sum(x['state']=='already-target' for x in results),flush=True)
# Try the reviewer permission once. If allowed, tag this reviewed batch; otherwise preserve the denial.
x=items[0]
body={'data':{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
r=req('PATCH','https://rest.api.transifex.com/resource_translations/'+x['id'],body)
_,flag=get(x)
if flag is not True:raise RuntimeError('review flag readback mismatch')
def mark(x):
 b={'data':{'id':x['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
 req('PATCH','https://rest.api.transifex.com/resource_translations/'+x['id'],b)
 _,f=get(x)
 if f is not True:raise RuntimeError('review flag readback mismatch '+str(x['row']))
 return x['row']
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 list(ex.map(mark,items[1:]))
print('review flags verified',len(items),flush=True)
