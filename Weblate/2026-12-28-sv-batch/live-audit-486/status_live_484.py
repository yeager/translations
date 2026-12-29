import json,time,requests
from pathlib import Path
from auth import token
b=Path(__file__).parent
keys=list(json.loads((b/'verified-live.json').read_text()))
s=requests.Session();s.headers['Authorization']='Token '+token()
out={}
for i,k in enumerate(keys):
 u='https://hosted.weblate.org/api/translations/'+k+'/sv/'
 for retry in range(5):
  r=s.get(u,timeout=60)
  if r.status_code!=429:break
  wait=int(r.headers.get('Retry-After','60'))
  if wait>180:raise RuntimeError('Rate limit requires wait '+str(wait))
  time.sleep(wait+2)
 if r.status_code==200:
  j=r.json();out[k]={'http':200,**{x:j.get(x) for x in ['total','translated','fuzzy','failing_checks','translated_percent','last_change']}}
 else:out[k]={'http':r.status_code}
 (b/'status-live-484.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(i+1,k,out[k],flush=True)
 if i<len(keys)-1:time.sleep(3)
