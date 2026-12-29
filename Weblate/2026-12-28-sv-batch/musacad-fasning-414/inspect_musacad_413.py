import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
ids=[238820919,238820922,238830229,238827984]
out=[]
for i in ids:
 r=s.get('https://hosted.weblate.org/api/units/'+str(i)+'/',timeout=60)
 if r.status_code==429:
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
  r=s.get('https://hosted.weblate.org/api/units/'+str(i)+'/',timeout=60)
 r.raise_for_status(); d=r.json()
 out.append({k:d.get(k) for k in ('id','source','target','context','approved','url','state')})
 time.sleep(3)
json.dump(out,open('musacad-413-current.json','w'),ensure_ascii=False,indent=2)
for d in out:print(d['id'],d['source'],d['target'],d['approved'])
