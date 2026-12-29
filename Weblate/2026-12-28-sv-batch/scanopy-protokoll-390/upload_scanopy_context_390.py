import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
plan=json.load(open('scanopy-context-390-plan.json'))
out=Path('scanopy-context-390-readback.json')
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
 assert j['source']==[x['source']],x['context']
 if j['target']!=[x['after']]:
  assert j['target']==[x['before']] and not j['approved'],x['context']
  call('PATCH',x['url'],json={'target':[x['after']],'state':20})
 j=call('GET',x['url'])
 assert j['target']==[x['after']],x['context']
 done.append(x);out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print('Verifierad',x['context'],flush=True)
print('Totalt',len(done))
