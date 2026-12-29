import requests,time,json,re
from collections import Counter
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
snap=json.load(open('musacad-chamfer-413-snapshot.json'))
out=Path('musacad-chamfer-414-readback.json');done=json.loads(out.read_text()) if out.exists() else []
def call(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
def translate(src):
 m=re.match(r'%1 (line was|lines were) chamfered',src);assert m
 parts=['%1 linje fasades' if m[1]=='line was' else '%1 linjer fasades']
 short=re.search(r', (%\d+) (?:was|were) too short',src)
 if short:parts.append('För korta: '+short[1])
 corner=re.search(r', (%\d+) corners? beside (?:an? )?arcs? (?:was|were) left',src)
 if corner:parts.append('Kvarlämnade hörn intill bågar: '+corner[1])
 return '. '.join(parts)+'.'
for x in snap:
 src=x['source'][0]
 if 'chamfered,' not in src and not re.fullmatch(r'%1 lines? (?:was|were) chamfered\.',src):continue
 if any(y['id']==x['id'] for y in done):continue
 t=translate(src)
 assert Counter(re.findall(r'%\d+',src))==Counter(re.findall(r'%\d+',t))
 url=f"https://hosted.weblate.org/api/units/{x['id']}/"
 a=call('GET',url);assert a['source']==x['source'] and not a['approved']
 if a['target']!=[t]:
  assert a['target']==x['target'],(x['id'],a['target'])
  call('PATCH',url,json={'target':[t],'state':20})
 b=call('GET',url);assert b['target']==[t]
 done.append({'id':x['id'],'source':src,'before':a['target'][0],'after':t})
 out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print(x['id'],'verifierad',flush=True)
print('Totalt',len(done))
