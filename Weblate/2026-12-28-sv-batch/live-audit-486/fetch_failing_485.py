import json,time,requests
from pathlib import Path
from auth import token
b=Path(__file__).parent
status=json.loads((b/'status-live-484.json').read_text())
s=requests.Session();s.headers['Authorization']='Token '+token()
out={}
for k,v in status.items():
 if v.get('http')!=200 or not v.get('failing_checks'):continue
 u='https://hosted.weblate.org/api/translations/'+k+'/sv/units/'
 params={'q':'has:check','page_size':200};arr=[]
 while u:
  for attempt in range(5):
   r=s.get(u,params=params,timeout=60)
   if r.status_code!=429:break
   delay=int(r.headers.get('Retry-After','60'))
   if delay>180:raise RuntimeError('Rate limit '+str(delay))
   time.sleep(delay+2)
  r.raise_for_status();j=r.json();arr.extend(j['results']);u=j['next'];params=None
  time.sleep(3)
 out[k]=[{x:z.get(x) for x in ['id','url','source','target','context','state','has_failing_check','flags']} for z in arr]
 (b/'failing-units-485.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(k,len(arr),flush=True)
