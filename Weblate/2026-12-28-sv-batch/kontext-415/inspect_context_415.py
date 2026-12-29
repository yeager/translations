import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
ids=[238852451,238846970,238837477,238838155,238841580,238852983]
out=[]
for i in ids:
 while True:
  r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status(); d=r.json();out.append({k:d.get(k) for k in ('id','source','target','context','approved','url','state')});time.sleep(3)
json.dump(out,open('context-415-snapshot.json','w'),ensure_ascii=False,indent=2)
for d in out:print(d['id'],d['context'],repr(d['source'][0])[:150],repr(d['target'][0])[:150],d['approved'])
