import pathlib,polib,requests,sys,json
from auth import token
D=pathlib.Path(__file__).parent
n=sys.argv[1]
src=polib.pofile(str(D/'live-sources/curvemole/messages-gettext/source.po'))
fix=json.loads((D/('core-fixes-'+n+'.json')).read_text())
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,t in fix.items():
 e=src[int(i)]
 if isinstance(t,list):p.append(polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,msgctxt=e.msgctxt,msgstr_plural=dict(enumerate(t))))
 else:p.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=t))
f=D/('core-fixes-'+n+'.po');p.save(str(f))
s=requests.Session();s.headers['Authorization']='Token '+token()
with f.open('rb') as stream:r=s.post('https://hosted.weblate.org/api/translations/curvemole/messages-gettext/sv/file/',files={'file':(f.name,stream,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=90)
print(r.status_code,r.text[:350]);r.raise_for_status()
(D/('core-fix-result-'+n+'.json')).write_text(r.text)
