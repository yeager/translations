import requests,time,json,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/ferret/app/sv/file/'
def fetch():
 r=s.get(u,timeout=120);r.raise_for_status()
 return polib.pofile(r.content.decode('utf-8-sig'))
p=polib.pofile('ferret-330-qa.po');live=fetch()
lookup={(e.msgctxt,e.msgid):e for e in live}
for e in p:
 old=lookup.get((e.msgctxt,e.msgid))
 assert old is not None and (not old.translated() or 'fuzzy' in old.flags),e.msgid
time.sleep(3)
with open('ferret-330-qa.po','rb') as f:r=s.post(u,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'ignore'},timeout=120)
r.raise_for_status();response=r.json();time.sleep(4)
live=fetch();lookup={(e.msgctxt,e.msgid):e for e in live}
bad=[e.msgid for e in p if (e.msgctxt,e.msgid) not in lookup or lookup[e.msgctxt,e.msgid].msgstr!=e.msgstr]
json.dump({'checked':len(p),'different':bad,'response':response},open('ferret-330-readback.json','w'),ensure_ascii=False,indent=2)
assert not bad;print('Verified',len(p))
