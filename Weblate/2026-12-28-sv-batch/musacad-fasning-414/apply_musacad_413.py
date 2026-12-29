import requests,time,json,re
from collections import Counter
from auth import token
from pathlib import Path
s=requests.Session();s.headers['Authorization']='Token '+token()
plan={
238820919:'%1 linje fasades, %2 var för kort och %3 hörn intill en båge lämnades kvar.',
238820922:'%1 linje fasades, %2 var för korta och %3 hörn intill en båge lämnades kvar.',
238830229:'✗ Ingen konverterare hittades i värdsystemets PATH. Är Flatpak-undantaget konfigurerat?'}
snapshot={x['id']:x for x in json.load(open('musacad-413-current.json'))}
out=Path('musacad-413-readback.json'); done=json.loads(out.read_text()) if out.exists() else []
def call(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
for i,t in plan.items():
 if any(x['id']==i for x in done):continue
 url=f'https://hosted.weblate.org/api/units/{i}/'
 a=call('GET',url);old=snapshot[i]
 assert a['source']==old['source'] and not a['approved']
 assert Counter(re.findall(r'%\d+',a['source'][0]))==Counter(re.findall(r'%\d+',t))
 if a['target']!=[t]:
  assert a['target']==old['target']
  call('PATCH',url,json={'target':[t],'state':20})
 b=call('GET',url);assert b['target']==[t]
 done.append({'id':i,'source':a['source'][0],'before':a['target'][0],'after':t,'verified':True})
 out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print(i,'återläst',flush=True)
