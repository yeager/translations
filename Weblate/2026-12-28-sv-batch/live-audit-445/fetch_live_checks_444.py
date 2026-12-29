import requests,time,json
from auth import token
from pathlib import Path
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/'
out={}
for key in ['omniget/frontend-json','musacad/musacad','scanopy/scanopy','nextcloud-budget/budget','ferret/app','openexpress/openexpress','neodb/neodb','meadowboard/server']:
 url=base+'translations/'+key+'/sv/units/?q=has%3Acheck'
 a=[]
 while url:
  for i in range(5):
   r=s.get(url,timeout=60)
   if r.status_code!=429:break
   delay=int(r.headers.get('Retry-After','60'))
   if delay>180:raise RuntimeError('Rate limited '+str(delay))
   time.sleep(delay+2)
  r.raise_for_status()
  j=r.json();a.extend(j['results']);url=j['next'];time.sleep(3)
 out[key]=a
 Path('live-checks-444.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(key,len(a),flush=True)
