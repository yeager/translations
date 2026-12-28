import requests,polib,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/ferret/app/sv/file/',timeout=180);r.raise_for_status()
p=polib.pofile(r.content.decode('utf-8-sig'));d={(e.msgctxt,e.msgid):e.msgstr for e in p}
local=polib.pofile('ferret-manual-a.po');bad=[(e.msgid,e.msgstr,d.get((e.msgctxt,e.msgid))) for e in local if d.get((e.msgctxt,e.msgid))!=e.msgstr]
open('ferret-manual-a-final-readback.json','w').write(json.dumps({'checked':len(local),'different':bad},ensure_ascii=False,indent=2));print('checked',len(local),'different',len(bad))
