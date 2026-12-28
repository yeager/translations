import requests,polib,pathlib,json
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/abstract-play/frontend/sv/file/',timeout=90);r.raise_for_status()
d=r.json();p=polib.pofile(str(D/'abstract-frontend-manual.po'))
def lookup(k):
 if k in d:return d[k]
 x=d
 for part in k.split('.'):
  if not isinstance(x,dict):return None
  x=x.get(part)
 return x
diff=[{'key':e.msgctxt,'source':e.msgid,'local':e.msgstr,'live':lookup(e.msgctxt)} for e in p if lookup(e.msgctxt)!=e.msgstr]
(D/'abstract-frontend-readback.json').write_text(json.dumps({'local':len(p),'different':diff},ensure_ascii=False,indent=2))
print('readback differences',len(diff))
