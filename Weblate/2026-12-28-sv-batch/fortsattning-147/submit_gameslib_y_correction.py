import requests,polib,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/'
p=polib.pofile('gameslib-y-correction.po')
with open('gameslib-y-correction.po','rb') as f:r=s.post(u+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=180)
r.raise_for_status();print(r.text,flush=True)
time.sleep(5)
out=[]
for e in p:
 r=s.get(u+'units/',params={'q':'source:"'+e.msgid.replace('"','\\"')+'"','page_size':100},timeout=90);r.raise_for_status()
 matches=[x for x in r.json()['results'] if x['context']==e.msgctxt and x['source']==[e.msgid]]
 assert len(matches)==1 and matches[0]['target']==[e.msgstr],e.msgctxt
 out.append([e.msgctxt,e.msgstr])
json.dump(out,open('gameslib-y-correction-readback.json','w'),ensure_ascii=False,indent=2)
