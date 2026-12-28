import requests,json,time,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
a=json.load(open('ferret-fuzzy-index.json'));p=polib.pofile('ferret-fuzzy.po');done=[]
for x,e in zip(a,p):
 u=x['url']
 for n in range(5):
  r=s.patch(u,json={'target':[e.msgstr],'state':20},timeout=90)
  if r.status_code==429:time.sleep(min(60,5*2**n));continue
  r.raise_for_status();break
 else:raise RuntimeError('rate limit')
 time.sleep(2)
 r=s.get(u,timeout=90);r.raise_for_status()
 assert r.json()['target']==[e.msgstr] and r.json()['state']>=20
 done.append(x['id_hash']);time.sleep(2)
 json.dump({'checked':len(done),'ids':done},open('ferret-fuzzy-readback.json','w'),indent=2)
print('verified',len(done))
