from pathlib import Path
import requests,time,json
p=Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
for c in ['main','changelog']:
 u=f'https://hosted.weblate.org/api/translations/easyeffects/{c}/sv/'
 for suffix,filename,params in [('file/',c+'.po',{'format':'po'}),('units/',c+'-checks.json',{'q':'has:check','page_size':100})]:
  for n in range(5):
   r=s.get(u+suffix,params=params,timeout=40)
   if r.status_code!=429:break
   time.sleep(min(180,int(r.headers.get('Retry-After','15'))))
  r.raise_for_status()
  if suffix=='file/':(p/filename).write_bytes(r.content)
  else:
   data=r.json();results=data['results']
   while data['next']:
    time.sleep(.5);r=s.get(data['next'],timeout=40);r.raise_for_status();data=r.json();results+=data['results']
   (p/filename).write_text(json.dumps([{k:x.get(k) for k in ['source','target','context','location']} for x in results],ensure_ascii=False,indent=2))
  time.sleep(.5)
