import requests,time,json,pathlib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
out=pathlib.Path('blocked-units-422');out.mkdir(exist_ok=True)
components=['abstract-play/gameslib-results','darktable/darktable-ui','helixscreen/helixscreen','libreget/frontend','meadowboard/web','openhangar/openhangar','pokemon-studio/pokemon-studio','rotorflight/rotorflight-configurator','yumaplayer/yumaplayer']
for c in components:
 url='https://hosted.weblate.org/api/translations/'+c+'/en/units/?page_size=1000';rows=[];status=200
 while url:
  for _ in range(5):
   r=s.get(url,timeout=90)
   if r.status_code!=429:break
   time.sleep(int(r.headers.get('Retry-After','60'))+2)
  if not r.ok:status=r.status_code;break
  j=r.json()
  rows.extend({k:x.get(k) for k in ('context','source','id')} for x in j['results'])
  url=j.get('next')
  time.sleep(3)
  if not j['results'] and url:raise RuntimeError('Empty page')
 name=c.replace('/','--')
 (out/(name+'.json')).write_text(json.dumps({'http':status,'rows':rows},ensure_ascii=False,indent=2))
 print(c,status,len(rows),flush=True)
