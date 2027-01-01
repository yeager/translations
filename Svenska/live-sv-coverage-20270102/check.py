from pathlib import Path
import sys,time,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,inventory
report={}
for project in ['f-droid','easyeffects','po4a','pypa','neoipc','unvanquished','hypha','noark','peach']:
 try:
  components=inventory(project);time.sleep(1)
 except Exception as e:
  report[project]={'error':type(e).__name__};continue
 rows=[]
 for c in components:
  slug=c['slug']
  r=session.get(BASE+f'/api/translations/{project}/{slug}/sv/',timeout=60)
  if r.status_code==429:
   report[project]={'partial':rows,'rate_limited':True};(p/'coverage.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit('Rate limited; stopped')
  if r.ok:
   j=r.json();rows.append({'component':slug,**{k:j.get(k) for k in ['total','translated','fuzzy','failing_checks','last_change']}})
  else:rows.append({'component':slug,'http':r.status_code})
  time.sleep(1)
 report[project]=rows
 (p/'coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(project,len(rows),'incomplete',[(r['component'],r.get('total',0)-r.get('translated',0),r.get('fuzzy')) for r in rows if r.get('total',0)>r.get('translated',0) or r.get('fuzzy',0)],flush=True)
