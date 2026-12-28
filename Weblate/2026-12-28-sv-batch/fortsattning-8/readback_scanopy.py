import requests,json,pathlib
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/scanopy/scanopy/sv/'
r=s.get(u+'file/',timeout=60);r.raise_for_status()
live=r.json();local=json.loads((D/'scanopy-reviewed.json').read_text())
diff={k:{'local':v,'live':live.get(k)} for k,v in local.items() if live.get(k)!=v}
(D/'scanopy-readback.json').write_text(json.dumps({'checked':len(local),'different':diff},ensure_ascii=False,indent=2))
(D/'scanopy-text.txt').write_text('\n'.join(local.values()))
print('checked',len(local),'different',len(diff))
