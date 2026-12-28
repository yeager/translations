import requests,polib,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/file/',timeout=180);r.raise_for_status()
def flat(o,k=''):
 if isinstance(o,dict):
  for a,b in o.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(o,str):yield k,o
d=dict(flat(r.json()));p=polib.pofile('gameslib-validation-k.po')
bad=[(e.msgctxt,e.msgstr,d.get(e.msgctxt)) for e in p if d.get(e.msgctxt)!=e.msgstr]
json.dump({'checked':len(p),'different':bad},open('gameslib-validation-k-readback.json','w'),ensure_ascii=False,indent=2)
print('checked',len(p),'different',len(bad))
