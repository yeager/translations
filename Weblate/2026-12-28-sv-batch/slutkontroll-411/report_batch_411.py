import json,requests,time,pathlib
from auth import token
P=pathlib.Path
a=json.loads(P('current-project-audit-411.json').read_text())
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/nextcloud-budget/budget/sv/',timeout=60)
r.raise_for_status();j=r.json()
a['nextcloud-budget']['budget']={'http':200,**{k:j.get(k) for k in ('total','translated','fuzzy','failing_checks')}}
P('current-project-audit-411-final.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))
lines=['# Svensk Weblate-status','','| Projekt | Komponent | Översatta | Fuzzy | Kontroller med anmärkning |','|---|---|---:|---:|---:|']
for project,cs in a.items():
 for component,v in cs.items():
  if component=='glossary':continue
  if v.get('http')==200:
   lines.append(f"| {project} | {component} | {v['translated']}/{v['total']} | {v['fuzzy']} | {v['failing_checks']} |")
  elif v.get('http')==404:lines.append(f'| {project} | {component} | Svenska saknas | – | – |')
  else:lines.append(f'| {project} | {component} | HTTP {v.get("http")} | – | – |')
lines+=['','OmniGets sex oöversatta poster har tom engelsk källtext. Weblate-statistik mäter tillstånd och kontroller, inte fullständig språklig kvalitet.','', 'De nio saknade svenska komponenterna har tidigare nekats med HTTP 403 vid skapande. Se aktiveringsvillkor-401. Nextcloud Budgets enda fuzzy-post korrigerades och återlästes efter ögonblicksbilden.']
P('batch-status-411.md').write_text('\n'.join(lines)+'\n')
print('Budget',a['nextcloud-budget']['budget'])
