import subprocess,json,time
from pathlib import Path
p=Path(__file__).parent
base='https://babblebird.dev/api/projects/lantharos/luft/areas/schelf/strings?lang=sv&filter=review'
url=base;rows=[]
while url:
 d=json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
 rows.extend(d['rows'])
 url=base+'&after='+d['next'] if d['next'] else None
 time.sleep(.5)
(p/'review-inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
for r in rows[:20]:print(r['key'],repr(r['body'][:130]),repr((r['translation'] or {}).get('body','')[:130]))
