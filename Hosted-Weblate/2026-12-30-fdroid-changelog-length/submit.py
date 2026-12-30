from pathlib import Path
import sys,json,requests
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'weblate-sv-batch-20261228'))
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
old=json.loads((p.parent/'fdroid-checks-sv-20261230/proposed.json').read_text())
new=json.loads((p/'proposed.json').read_text())
base={str(u['id']):u for u in json.loads((p.parent/'fdroid-checks-sv-20261230/baseline.json').read_text())['client-changelog']}
result=[]
for i,t in new.items():
 url=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(url,timeout=60);r.raise_for_status();u=r.json()
 if u['source']!=base[i]['source'] or u['target']!=[old[i]]:
  result.append({'id':i,'skipped':'live changed'});continue
 r=s.patch(url,json={'target':[t],'state':20},timeout=60)
 item={'id':i,'http':r.status_code}
 if r.ok:
  rr=s.get(url,timeout=60);item['verified']=rr.ok and rr.json()['target']==[t]
 else:item['error']=r.text[:300]
 result.append(item)
 (p/'submission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print(item,flush=True)
(p/'submission.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
