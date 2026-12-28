import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
plan=json.load(open('musacad-336-plan.json'));done=[]
for x in plan:
 r=s.get(x['url'],timeout=60);r.raise_for_status();j=r.json()
 assert j['source']==[x['source']] and j['context']==x['context'] and j['target']==[x['before']]
 time.sleep(2)
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(2)
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
 done.append(x);time.sleep(2)
json.dump(done,open('musacad-336-readback.json','w'),ensure_ascii=False,indent=2)
print('Verified',len(done))
