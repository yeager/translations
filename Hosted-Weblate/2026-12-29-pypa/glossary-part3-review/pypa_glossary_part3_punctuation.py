from pathlib import Path
import requests,json,polib,time
from auth import token
out=Path(__file__).resolve().parent/'pypa-glossary-part3-review-20261229'
a=json.loads((out/'audit.json').read_text())
x=next(x for x in a if x['id']==214744727)
old=x['after'];assert old.endswith(' är')
new=old+':'
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get(x['url'],timeout=60);r.raise_for_status()
assert r.json()['target']==[old]
r=s.patch(x['url'],json={'target':[new],'state':20},timeout=60);r.raise_for_status()
time.sleep(2)
r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[new]
x['after']=new
(out/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
p=polib.pofile(str(out/'delta.po'))
e=next(e for e in p if e.msgctxt=='214744727');assert e.msgstr==old;e.msgstr=new;p.save(str(out/'delta.po'))
(out/'text.txt').write_text('\n'.join(x['after'] for x in a))
print('Verified punctuation correction')
