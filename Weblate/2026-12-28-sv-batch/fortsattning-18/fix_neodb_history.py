import pathlib,polib,json,requests,time
from auth import token
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/neodb/neodb/source.po'))[591]
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/neodb/neodb/sv/'
def read():
 r=s.get(u+'file/',timeout=40);r.raise_for_status()
 return next(e for e in polib.pofile(r.content.decode('utf-8-sig')) if (e.msgctxt,e.msgid)==(src.msgctxt,src.msgid))
assert read().msgstr=='Historik'
p=polib.POFile();p.metadata=polib.pofile(str(D/'neodb-next.po')).metadata
p.append(polib.POEntry(msgctxt=src.msgctxt,msgid=src.msgid,msgstr='Historia'))
f=D/'neodb-history-fix.po';p.save(str(f));time.sleep(2)
with f.open('rb') as h:r=s.post(u+'file/',files={'file':('sv.po',h,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=90)
r.raise_for_status();res=r.json();time.sleep(3)
assert read().msgstr=='Historia'
(D/'neodb-history-fix.json').write_text(json.dumps({'response':res,'verified':1},indent=2));print(res)
