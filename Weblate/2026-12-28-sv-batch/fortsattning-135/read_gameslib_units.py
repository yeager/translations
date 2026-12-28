import requests,polib,json,sys,time
from auth import token
from urllib.parse import urlparse
suffix=sys.argv[1]
s=requests.Session();s.headers['Authorization']='Token '+token()
url='https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/units/?q=state%3Atranslated&page_size=1000'
d={}
while url:
 for attempt in range(5):
  try:
   r=s.get(url,timeout=100)
   if r.status_code in (423,429,502,503,504):time.sleep(min(60,5*2**attempt));continue
   r.raise_for_status(); break
  except requests.RequestException:
   if attempt==4:raise
   time.sleep(5*2**attempt)
 else: raise RuntimeError('Weblate unavailable')
 j=r.json()
 for u in j['results']:d[(u['context'],tuple(u['source']))]=u['target']
 url=j['next']
p=polib.pofile('gameslib-validation-'+suffix+'.po')
bad=[(e.msgctxt,e.msgstr,d.get((e.msgctxt,(e.msgid,)))) for e in p if d.get((e.msgctxt,(e.msgid,)))!=[e.msgstr]]
json.dump({'checked':len(p),'different':bad,'method':'Weblate translated units API'},open('gameslib-validation-'+suffix+'-readback.json','w'),ensure_ascii=False,indent=2)
print('checked',len(p),'different',len(bad))
if bad:sys.exit(1)
