import requests,polib,time,sys,json
from auth import token
tag=sys.argv[1];p=polib.pofile('gameslib-'+tag+'.po')
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/'
with open('gameslib-'+tag+'.po','rb') as f:r=s.post(u+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'ignore'},timeout=180)
r.raise_for_status();print(r.text,flush=True)
json.dump(r.json(),open('gameslib-'+tag+'-post.json','w'),indent=2)
time.sleep(8)
url=u+'units/?q=state%3Atranslated&page_size=1000';d={}
while url:
 for i in range(5):
  r=s.get(url,timeout=100)
  if r.status_code in (423,429,502,503,504):time.sleep(min(60,5*2**i));continue
  r.raise_for_status();break
 else:raise RuntimeError('Weblate unavailable')
 j=r.json()
 for x in j['results']:d[(x['context'],x['source'][0])]=x['target']
 url=j['next']
bad=[e.msgctxt for e in p if d.get((e.msgctxt,e.msgid))!=[e.msgstr]]
json.dump({'checked':len(p),'different':bad},open('gameslib-'+tag+'-readback.json','w'),indent=2)
assert not bad,bad
