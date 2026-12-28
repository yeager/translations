import requests,polib,pathlib,json
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/openexpress/openexpress/sv/file/',timeout=90);r.raise_for_status()
live=polib.pofile(r.content.decode('utf-8'));local=polib.pofile(str(D/'openexpress-manual.po'))
m={(e.msgctxt,e.msgid):e.msgstr for e in live if not e.obsolete}
diff=[{'context':e.msgctxt,'source':e.msgid,'local':e.msgstr,'live':m.get((e.msgctxt,e.msgid))} for e in local if m.get((e.msgctxt,e.msgid))!=e.msgstr]
(D/'openexpress-manual-readback.json').write_text(json.dumps({'local':len(local),'differences':diff},ensure_ascii=False,indent=2))
print('differences',len(diff));print(json.dumps(diff,ensure_ascii=False,indent=2)[:2500])
