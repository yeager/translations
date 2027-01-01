import subprocess,json,time
from pathlib import Path
p=Path(__file__).parent
wanted={r['key']:r for r in json.loads((p/'changes.json').read_text())}
base='https://babblebird.dev/api/projects/lantharos/luft/areas/schelf/strings?lang=sv&filter=all'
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
out={'found':len(found),'missing':sorted(set(wanted)-set(found)),'entries':found}
(p/'verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('found',len(found),'missing',out['missing'],'mismatches',[(k,v['body']) for k,v in found.items() if not v['matches']][:12],'stale',sum(bool(v['stale']) for v in found.values()))
