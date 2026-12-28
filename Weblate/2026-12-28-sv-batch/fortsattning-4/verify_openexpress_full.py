import requests,polib,pathlib,json
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/openexpress/openexpress/sv/file/',timeout=90);r.raise_for_status()
live=polib.pofile(r.content.decode('utf-8'));local=polib.pofile(str(D/'openexpress-reviewed-35-870.po'))
def val(e):return e.msgstr_plural if e.msgid_plural else e.msgstr
m={(e.msgctxt,e.msgid):val(e) for e in live if not e.obsolete}
diff=[{'source':e.msgid,'local':val(e),'live':m.get((e.msgctxt,e.msgid))} for e in local if m.get((e.msgctxt,e.msgid))!=val(e)]
(D/'openexpress-full-readback.json').write_text(json.dumps({'local':len(local),'different':diff},ensure_ascii=False,indent=2))
print('readback differences',len(diff))
