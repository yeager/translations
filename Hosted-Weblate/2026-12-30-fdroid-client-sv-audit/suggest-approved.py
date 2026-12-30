import sys,json
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,pages
delta=json.loads((p/'delta.json').read_text())
wanted={d['source']:d for d in delta}
report=[]
for u in pages('/api/translations/f-droid/f-droid/sv/units/?page_size=100'):
 d=wanted.get(u['source'][0])
 if not d or u['target']!=[d['before']] or not u['approved']:continue
 url=BASE+f"/api/units/{u['id']}/suggestions/"
 r=session.get(url,timeout=30);r.raise_for_status()
 j=r.json();suggestions=j.get('results',[]) if isinstance(j,dict) else j
 if not any(s.get('target')==[d['after']] for s in suggestions):
  r=session.post(url,json={'target':[d['after']]},timeout=30)
  status=r.status_code
 else:status='already-present'
 r=session.get(url,timeout=30);r.raise_for_status()
 j=r.json();suggestions=j.get('results',[]) if isinstance(j,dict) else j
 report.append({'index':d['index'],'http':status,'verified':any(s.get('target')==[d['after']] for s in suggestions)})
(p/'suggestions.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
