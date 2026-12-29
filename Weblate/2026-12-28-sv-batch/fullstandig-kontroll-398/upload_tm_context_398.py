import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
def req(m,url,**kw):
 while True:
  r=s.request(m,url,timeout=90,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
out=Path('tm-context-398-readback.json');done=json.loads(out.read_text()) if out.exists() else []
for x in json.load(open('tm-context-398-plan.json')):
 if any(z['url']==x['url'] for z in done):continue
 u=req('GET',x['url'])
 assert u['source']==[x['source']] and not u['approved']
 if u['target']!=[x['after']]:
  assert u['target']==[x['target']]
  req('PATCH',x['url'],json={'target':[x['after']],'state':20})
 assert req('GET',x['url'])['target']==[x['after']]
 done.append(x);out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print('Verifierad',x['project'],x['source'],flush=True)
