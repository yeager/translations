import concurrent.futures,json,time
from pathlib import Path
import requests
D=Path(__file__).parent;TOKEN=next(s.split('=',1)[1].strip() for s in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if s.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};S=requests.Session()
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
def apply(x):
 url='https://rest.api.transifex.com/resource_translations/'+x['id'];a=req('GET',url).json()['data']['attributes'];old=a['strings'].get('other')
 if old==x['target']:return {'row':x['row'],'translation':old,'state':'already-target'}
 if old!=x['old']:raise RuntimeError('conflict row '+str(x['row']))
 b={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}};req('PATCH',url,b)
 a=req('GET',url).json()['data']['attributes'];v=a['strings'].get('other')
 if v!=x['target']:raise RuntimeError('readback mismatch row '+str(x['row']))
 return {'row':x['row'],'translation':v,'state':'updated'}
items=json.load(open(D/'batch-003-proposal.json'));out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,x in enumerate(ex.map(apply,items),1):
  out.append(x)
  if i%5==0:print('verified',i,'/',len(items),flush=True)
(D/'batch-003-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('saved',sum(x['state']=='updated' for x in out),'verified',len(out))
