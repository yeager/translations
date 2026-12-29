import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
url='https://hosted.weblate.org/api/translations/libreget/frontend/en/units/?page_size=1000'
out=[]
while url:
 while True:
  r=s.get(url,timeout=90)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();d=r.json()
 out.extend({k:x.get(k) for k in ('context','source','target','id')} for x in d['results'])
 url=d.get('next')
 print(len(out),'av',d['count'],flush=True)
 time.sleep(3)
json.dump(out,open('libreget-en-units-420.json','w'),ensure_ascii=False,indent=2)
