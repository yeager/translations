import requests,time,json,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/ferret/app/sv/file/'
with open('ferret-plurals-fix.po','rb') as f:r=s.post(u,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
open('ferret-plurals-fix-post.json','w').write(r.text);r.raise_for_status();time.sleep(3)
r=s.get(u,timeout=180);r.raise_for_status();live=polib.pofile(r.content.decode('utf-8-sig'));d={(e.msgctxt,e.msgid):e.msgstr for e in live}
p=polib.pofile('ferret-plurals.po');bad=[e.msgid for e in p if d.get((e.msgctxt,e.msgid))!=e.msgstr]
open('ferret-plurals-final-readback.json','w').write(json.dumps({'checked':len(p),'different':bad},ensure_ascii=False,indent=2));print('checked',len(p),'different',len(bad))
