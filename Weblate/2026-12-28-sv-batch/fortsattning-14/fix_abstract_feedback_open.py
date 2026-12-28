import pathlib,polib,json,requests,time
from auth import token
D=pathlib.Path(__file__).parent
p=polib.pofile(str(D/'abstract-frontend-next.po'))
sel=[e for e in p if e.msgctxt in ('feedback.status.open',)]
assert len(sel)==1 and all(e.msgstr=='Öppet' for e in sel)
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/frontend/sv/'
def lookup(d,k):
 if k in d:return d[k]
 for part in k.split('.'):
  if not isinstance(d,dict):return None
  d=d.get(part)
 return d
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=r.json()
assert all(lookup(live,e.msgctxt)=='Öppna' for e in sel)
out=polib.POFile();out.metadata=p.metadata
for e in sel:out.append(e)
f=D/'abstract-frontend-feedback-open-fix.po';out.save(str(f));time.sleep(2)
with f.open('rb') as h:r=s.post(u+'file/',files={'file':('sv.po',h,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();res=r.json();time.sleep(3)
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=r.json()
assert all(lookup(live,e.msgctxt)==e.msgstr for e in sel)
(D/'abstract-frontend-feedback-open-fix.json').write_text(json.dumps({'response':res,'verified':len(sel)},indent=2));print(res)
