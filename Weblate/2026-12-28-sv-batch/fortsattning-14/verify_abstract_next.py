import requests,polib,json,pathlib
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/abstract-play/frontend/sv/file/',timeout=90);r.raise_for_status();live=r.json()
def lookup(k):
 if k in live:return live[k]
 x=live
 for part in k.split('.'):
  if not isinstance(x,dict):return None
  x=x.get(part)
 return x
p=polib.pofile(str(D/'abstract-frontend-next.po'))
diff=[e.msgctxt for e in p if lookup(e.msgctxt)!=e.msgstr]
(D/'abstract-frontend-next-readback.json').write_text(json.dumps({'checked':len(p),'different':diff},indent=2))
print('checked',len(p),'different',len(diff))
