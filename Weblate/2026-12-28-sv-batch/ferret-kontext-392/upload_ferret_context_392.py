import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
plan=json.load(open('ferret-context-392-plan.json'))
out=Path('ferret-context-392-readback.json')
done=json.loads(out.read_text()) if out.exists() else []
def call(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=90,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
for x in plan:
 if any(d['url']==x['url'] for d in done):continue
 j=call('GET',x['url'])
 assert j['source']==[x['source']],x['source'][:45]
 if j['target']!=[x['after']]:
  assert j['target']==[x['before']] and not j['approved'],x['source'][:45]
  call('PATCH',x['url'],json={'target':[x['after']],'state':20})
 j=call('GET',x['url'])
 assert j['target']==[x['after']],x['source'][:45]
 done.append(x);out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print('Verifierad',x['source'][:45],flush=True)
print('Totalt',len(done))
