import requests,time,pathlib,json,sys
from auth import token
D=pathlib.Path(__file__).parent;n=sys.argv[1]
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/curvemole/interface-qt/sv/'
b=s.get(u,timeout=60);b.raise_for_status()
with (D/'qt-manual.ts').open('rb') as f:r=s.post(u+'file/',files={'file':('qt-manual.ts',f,'application/xml')},data={'method':'translate','conflicts':'ignore'},timeout=120)
r.raise_for_status();time.sleep(2);a=s.get(u,timeout=60);a.raise_for_status()
j={'before':b.json()['translated'],'after':a.json()['translated'],'response':r.json()}
(D/('qt-manual-result-'+n+'.json')).write_text(json.dumps(j,indent=2));print(j)
