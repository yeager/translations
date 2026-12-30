from auth import token
from pathlib import Path
import requests,json
s=requests.Session();s.headers['Authorization']='Token '+token()
for c in ['server','dev']:
 r=s.get('https://hosted.weblate.org/api/translations/peach/'+c+'/sv/',timeout=60);r.raise_for_status()
 url=r.json()['units_list_url'];a=[];params={'page_size':1000}
 while url:
  r=s.get(url,params=params,timeout=90);r.raise_for_status();d=r.json()
  a.extend(d['results']);url=d['next'];params=None
 Path('/tmp/peach-'+c+'-live.json').write_text(json.dumps(a,ensure_ascii=False))
 print(c,len(a))
