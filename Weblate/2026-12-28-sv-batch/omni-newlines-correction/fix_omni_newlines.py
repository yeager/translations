import json,time,requests
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/omniget/frontend-json/sv/'
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=dict(flat(r.json()))
keys=['downloads.tools.link_router.placeholder','downloads.tools.post_text.placeholder']
out={}
for key in keys:
 old=live[key];assert old==r'https://…\nhttps://…',repr(old)
 x=out
 for k in key.split('.')[:-1]:x=x.setdefault(k,{})
 x[key.split('.')[-1]]=old.replace(r'\n','\n')
with open('omniget-newlines-fix.json','w') as f:json.dump(out,f,ensure_ascii=False,indent=2)
time.sleep(3)
with open('omniget-newlines-fix.json','rb') as f:r=s.post(u+'file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3)
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=dict(flat(r.json()))
assert all(live[k]=='https://…\nhttps://…' for k in keys)
print('Verified',len(keys),'newline corrections')
