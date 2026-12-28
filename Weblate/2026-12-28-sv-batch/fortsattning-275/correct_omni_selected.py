import json,time,requests,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/omniget/frontend-json/sv/'
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
def get():
 r=s.get(u+'file/',timeout=90);r.raise_for_status();return dict(flat(r.json()))
p=polib.pofile('omniget-live-en.po')
changes={4046:('Flyttbar disk','Löstagbar'),4783:('Flyttbara enheter','Löstagbara enheter')}
live=get();out={};qa=[]
for i,(old,new) in changes.items():
 e=p[i];assert live[e.msgctxt]==old,(i,live[e.msgctxt]);x=out
 for k in e.msgctxt.split('.')[:-1]:x=x.setdefault(k,{})
 x[e.msgctxt.split('.')[-1]]=new
 qa.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
q=polib.POFile();q.extend(qa);q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'};q.save('omni-removable-fix.po')
with open('omni-removable-fix.json','w') as f:json.dump(out,f,ensure_ascii=False,indent=2)
time.sleep(3)
with open('omni-removable-fix.json','rb') as f:r=s.post(u+'file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3);live=get()
assert all(live[p[i].msgctxt]==new for i,(_,new) in changes.items())
print('Verified',len(changes))
