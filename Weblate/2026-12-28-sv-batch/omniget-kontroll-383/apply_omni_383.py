import json,time,requests
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
rows=json.load(open('omni-review-383-live.json'))
key='downloads.tools.tv_library.placeholder'
x=next(r for r in rows if r['context']==key)
r=s.get(x['url'],timeout=60);r.raise_for_status();j=r.json()
assert j['context']==key and j['source']==x['source'] and j['target']==x['current'], 'Live value changed'
time.sleep(3)
r=s.patch(x['url'],json={'target':[x['proposal']],'state':j['state']},timeout=60)
print('write',r.status_code)
print(r.text[:800] if not r.ok else 'ok');r.raise_for_status();time.sleep(3)
r=s.get(x['url'],timeout=60);r.raise_for_status();j=r.json()
assert j['target']==[x['proposal']], 'Readback mismatch'
json.dump({'context':key,'source':x['source'],'before':x['current'],'after':j['target'],'verified':True},open('omni-review-383-readback.json','w'),ensure_ascii=False,indent=2)
print('verified',key)
