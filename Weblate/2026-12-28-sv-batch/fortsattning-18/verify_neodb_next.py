import pathlib,requests,polib,json
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/neodb/neodb/sv/file/',timeout=180);r.raise_for_status()
live=polib.pofile(r.content.decode('utf-8-sig'))
v={(e.msgctxt,e.msgid):(e.msgstr,dict(e.msgstr_plural)) for e in live}
p=polib.pofile(str(D/'neodb-next.po'))
diff=[e.msgid for e in p if v.get((e.msgctxt,e.msgid))!=(e.msgstr,dict(e.msgstr_plural))]
(D/'neodb-next-readback.json').write_text(json.dumps({'checked':len(p),'different':diff},ensure_ascii=False,indent=2))
print('checked',len(p),'different',len(diff))
