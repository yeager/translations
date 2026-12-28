import requests,time,json,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/omniget/frontend-json/sv/'
r=s.get(u,timeout=60);r.raise_for_status();before=r.json()['translated'];time.sleep(3)
with open('omniget-common2.json','rb') as f:r=s.post(u+'file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'ignore'},timeout=180)
r.raise_for_status();res=r.json();time.sleep(3)
r=s.get(u+'file/',timeout=180);r.raise_for_status()
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
live=dict(flat(r.json()));p=polib.pofile('omniget-common2-qa.po')
bad=[(e.msgctxt,e.msgstr,live.get(e.msgctxt)) for e in p if live.get(e.msgctxt)!=e.msgstr]
time.sleep(3);r=s.get(u,timeout=60);r.raise_for_status();after=r.json()['translated']
json.dump({'before':before,'after':after,'response':res,'checked':len(p),'different':bad},open('omniget-common2-readback.json','w'),ensure_ascii=False,indent=2)
print(before,after,'checked',len(p),'different',len(bad))
