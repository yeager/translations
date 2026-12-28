import json,time,requests
from auth import token
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/omniget/frontend-json/sv/file/'
def get():
 r=s.get(u,timeout=90);r.raise_for_status();return dict(flat(r.json()))
live=get();expected=json.load(open('omni-correction-expected.json'))
assert all(live.get(k)==v for k,v in expected.items()),'Live values changed'
time.sleep(3)
with open('omni-correction.json','rb') as f:r=s.post(u,files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3);live=get()
wanted=dict(flat(json.load(open('omni-correction.json'))))
bad=[k for k,v in wanted.items() if live.get(k)!=v]
json.dump({'checked':len(wanted),'different':bad},open('omni-correction-readback.json','w'))
assert not bad;print('Verified',len(wanted))
