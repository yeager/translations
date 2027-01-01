import json,gzip,time,requests
from pathlib import Path
p=Path(__file__).parent
base='https://babblebird.dev/api/projects/lantharos/luft'
s=requests.Session()
def get(url):
 for n in range(4):
  r=s.get(url,timeout=60)
  if r.status_code==429:
   delay=int(r.headers.get('Retry-After','60'))
   if delay>120:raise RuntimeError('Rate limited; retry later')
   time.sleep(delay);continue
  r.raise_for_status();return r.json()
 raise RuntimeError('Rate limited')
areas=get(base+'/areas?lang=sv');rows=[]
for a in areas:
 root=base+'/areas/'+a['slug']+'/strings?lang=sv&filter=all';url=root
 while url:
  d=get(url)
  for r in d['rows']:
   t=r.get('translation') or {}
   rows.append(dict(area=a['slug'],key=r['key'],file=r['file'],source=r['body'],target=t.get('body'),state=t.get('state'),stale=t.get('stale')))
  url=root+'&after='+str(d['next']) if d['next'] else None
  time.sleep(.3)
with gzip.open(p/'catalog.json.gz','wt',encoding='utf-8') as f:json.dump(rows,f,ensure_ascii=False)
print('Collected',len(rows),'areas',len(areas))
