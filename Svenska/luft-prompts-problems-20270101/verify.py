import subprocess,json,time
from pathlib import Path
p=Path(__file__).parent
wanted={r['key']:r for r in json.loads((p/'changes.json').read_text())}
base='https://babblebird.dev/api/projects/lantharos/luft/areas/prompts-and-app-requests/strings?lang=sv&filter=all'
url=base;found={}
while url:
 d=json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
 for r in d['rows']:
  k=r['key']
  if k in wanted:
   t=r.get('translation') or {}
   found[k]={'body':t.get('body'),'state':t.get('state'),'stale':t.get('stale'),'matches':t.get('body')==wanted[k]['after'],'source_unchanged':r['body']==wanted[k]['source']}
 url=base+'&after='+d['next'] if d['next'] else None
 time.sleep(.5)
(p/'verification.json').write_text(json.dumps({'found':len(found),'missing':sorted(set(wanted)-set(found)),'entries':found},ensure_ascii=False,indent=2)+'\n')
print('found',len(found),'mismatches',[(k,v['body']) for k,v in found.items() if not v['matches']],'stale',sum(bool(v['stale']) for v in found.values()))
