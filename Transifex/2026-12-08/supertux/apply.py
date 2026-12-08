import concurrent.futures, json, time
from pathlib import Path
import requests
D=Path(__file__).parent
TOKEN=next(s.split('=',1)[1].strip() for s in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if s.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
S=requests.Session()
def request(method,url,payload=None):
 for n in range(8):
  try:
   r=S.request(method,url,headers=H,json=payload,timeout=(8,30))
   if r.status_code==429:
    time.sleep(float(r.headers.get('Retry-After',min(2+n*2,30))));continue
   if r.status_code>=500:
    time.sleep(min(2+n*2,30));continue
   r.raise_for_status();return r
  except requests.RequestException:
   if n==7: raise
   time.sleep(min(2+n*2,30))
 raise RuntimeError('retry limit')
def get(r):
 a=request('GET','https://rest.api.transifex.com/resource_translations/'+r['id']).json()['data']['attributes']
 return {'id':r['id'],'translation':a.get('strings',{}).get('other'),'reviewed':a.get('reviewed')}
def patch_text(x):
 now=get(x)
 if now['translation']==x['target']: return {'row':x['row'],'state':'already-target'}
 if now['translation']!=x['old']: return {'row':x['row'],'state':'conflict','current':now['translation']}
 body={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 request('PATCH','https://rest.api.transifex.com/resource_translations/'+x['id'],body)
 now=get(x)
 if now['translation']!=x['target']: raise RuntimeError(f"readback mismatch row {x['row']}")
 return {'row':x['row'],'state':'updated','translation':now['translation']}
def mark(r):
 now=get(r)
 if now['reviewed'] is True:return {'id':r['id'],'reviewed':True}
 body={'data':{'id':r['id'],'type':'resource_translations','attributes':{'reviewed':True}}}
 request('PATCH','https://rest.api.transifex.com/resource_translations/'+r['id'],body)
 now=get(r)
 if now['reviewed'] is not True: raise RuntimeError('review flag not set '+r['id'])
 return {'id':r['id'],'reviewed':True}
proposal=json.load(open(D/'proposal.json'))
rows=json.load(open(D/'before.json'))
changed=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,result in enumerate(ex.map(patch_text,proposal),1):
  changed.append(result)
  if result['state']=='conflict':
   (D/'conflicts.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2)+'\n')
   raise RuntimeError(f"conflict at row {result['row']}")
  if i%20==0:print('updated/readback',i,'/',len(proposal),flush=True)
(D/'write-readback.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2)+'\n')
print('text writes',sum(x['state']=='updated' for x in changed),'already target',sum(x['state']=='already-target' for x in changed),flush=True)
flags=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,result in enumerate(ex.map(mark,rows),1):
  flags.append(result)
  if i%100==0:print('review flags',i,'/',len(rows),flush=True)
print('all reviewed',len(flags),flush=True)
