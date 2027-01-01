import sys,json,time
from pathlib import Path
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','settings','shell']:
 for lang in ['en','sv']:
  r=session.get(f'{BASE}/api/translations/peach/{c}/{lang}/file/',timeout=90)
  r.raise_for_status()
  (p/f'{c}.{lang}.json').write_bytes(r.content)
  time.sleep(1)
