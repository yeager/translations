import subprocess,json,time,collections
from pathlib import Path
p=Path(__file__).parent
base='https://babblebird.dev/api/projects/lantharos/luft'
def get(url):
 return json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
areas=get(base+'/areas?lang=sv')
allrows=[]
for a in areas:
 if not a['progress']['problems']:continue
 root=base+'/areas/'+a['slug']+'/strings?lang=sv&filter=problems'
 url=root
 while url:
  d=get(url)
  for r in d['rows']:
   t=r.get('translation') or {}
   allrows.append({'area':a['slug'],'key':r['key'],'file':r['file'],'source':r['body'],'target':t.get('body'),'flags':t.get('flags'),'comment':r.get('comment'),'section':r.get('section')})
  url=root+'&after='+d['next'] if d['next'] else None
  time.sleep(.35)
(p/'problems.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
print('Collected',len(allrows),'flags',dict(collections.Counter(r['flags'] for r in allrows)))
