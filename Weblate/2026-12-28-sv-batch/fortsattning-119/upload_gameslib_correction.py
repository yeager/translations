import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/abstract-play/gameslib/sv/file/'
with open('gameslib-correction.po','rb') as f:r=s.post(u,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=180)
r.raise_for_status();res=r.json();time.sleep(4)
r=s.get(u,timeout=240);r.raise_for_status()
j=r.json();v=j['status']['DAMAGE']
json.dump({'response':res,'live':v},open('gameslib-correction-readback.json','w'),ensure_ascii=False,indent=2)
assert v=='Mottagen skada';print(v)
