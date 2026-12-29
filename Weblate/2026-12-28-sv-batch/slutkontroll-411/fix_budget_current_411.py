import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
def req(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=90,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
url='https://hosted.weblate.org/api/units/238986821/'
u=req('GET',url)
source='Track shares, funds and ETFs. Enter what you buy and sell and type in a price now and then to see what each holding is worth and what every sale gained.'
target='Följ aktier, fonder och börshandlade fonder. Ange vad du köper och säljer och skriv in ett pris då och då för att se vad varje innehav är värt och resultatet av varje försäljning.'
assert u['source']==[source] and u['fuzzy'] and not u['approved']
before=u['target']
req('PATCH',url,json={'target':[target],'state':20})
v=req('GET',url);assert v['target']==[target] and not v['fuzzy']
Path('budget-411-readback.json').write_text(json.dumps({'source':source,'before':before,'target':target,'url':url,'verified':True},ensure_ascii=False,indent=2))
print('Återläst och verifierad')
