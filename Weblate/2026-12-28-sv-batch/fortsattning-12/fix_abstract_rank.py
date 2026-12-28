import pathlib,polib,json,requests,time
from auth import token
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/abstract-play/frontend/source.po'))
vals={417:'Det här spelet kommer inte att rankas på grund av de valda varianterna.',418:'Undervisningsspel rankas aldrig.',421:'Undervisning (orankad)',471:'Spelet kommer att rankas.',472:'Spelet kommer inte att rankas.'}
p=polib.POFile();p.metadata=polib.pofile(str(D/'abstract-frontend-manual.po')).metadata
for i,t in vals.items():
 e=src[i];p.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
p.save(str(D/'abstract-frontend-rank-fix.po'))
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/frontend/sv/'
def lookup(d,k):
 if k in d:return d[k]
 for part in k.split('.'):
  if not isinstance(d,dict):return None
  d=d.get(part)
 return d
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=r.json()
old=polib.pofile(str(D/'abstract-frontend-next.po'))
expected={e.msgctxt:e.msgstr for e in old}
assert all(lookup(live,e.msgctxt)==expected[e.msgctxt] for e in p)
time.sleep(2)
with (D/'abstract-frontend-rank-fix.po').open('rb') as f:r=s.post(u+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();result=r.json();time.sleep(3)
r=s.get(u+'file/',timeout=90);r.raise_for_status();live=r.json()
assert all(lookup(live,e.msgctxt)==e.msgstr for e in p)
(D/'abstract-frontend-rank-fix.json').write_text(json.dumps({'response':result,'verified':len(p)},indent=2));print(result)
