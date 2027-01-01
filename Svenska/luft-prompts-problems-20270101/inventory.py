import subprocess,json,time
from pathlib import Path
p=Path(__file__).parent
base='https://babblebird.dev/api/projects/lantharos/luft/areas/prompts-and-app-requests/strings?lang=sv&filter=problems'
url=base;rows=[]
while url:
 d=json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
 rows.extend(d['rows']);url=base+'&after='+d['next'] if d['next'] else None
 time.sleep(.5)
(p/'inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for i,r in enumerate(rows):print(i,r['key'],repr(r['body'][:250]),'|',repr((r['translation'] or {}).get('body','')[:300]))
