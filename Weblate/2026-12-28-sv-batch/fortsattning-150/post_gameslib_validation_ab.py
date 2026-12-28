import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/file/'
with open('gameslib-validation-ab.po','rb') as f:r=s.post(u,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'ignore'},timeout=240)
r.raise_for_status();json.dump(r.json(),open('gameslib-validation-ab-post.json','w'),indent=2);print(r.text,flush=True)
