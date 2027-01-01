import subprocess,json,time,collections
from pathlib import Path
p=Path(__file__).parent
wanted={(r['area'],r['key']):r for r in json.loads((p/'changes.json').read_text())}
found={}
for area in sorted({a for a,k in wanted}):
 base='https://babblebird.dev/api/projects/lantharos/luft/areas/'+area+'/strings?lang=sv&filter=all'
 url=base
 while url:
  d=json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
  for r in d['rows']:
   ident=(area,r['key'])
   if ident in wanted:
    t=r.get('translation') or {};w=wanted[ident]
    found['/'.join(ident)]={'body':t.get('body'),'state':t.get('state'),'stale':t.get('stale'),'matches':t.get('body')==w['after'],'source_unchanged':r['body']==w['source']}
  url=base+'&after='+d['next'] if d['next'] else None
  time.sleep(.35)
(p/'verification.json').write_text(json.dumps(found,ensure_ascii=False,indent=2)+'\n')
print('found',len(found),'mismatches',[(k,v['body']) for k,v in found.items() if not v['matches']],'states',dict(collections.Counter((v['state'],v['stale'],v['source_unchanged']) for v in found.values())))
