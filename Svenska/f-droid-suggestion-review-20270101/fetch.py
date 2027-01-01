from pathlib import Path
import sys,time,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
for c in ['f-droid','website','fdroidserver','fdroiddata']:
 r=session.get(BASE+f'/api/translations/f-droid/{c}/sv/file/',timeout=90)
 r.raise_for_status()
 (p/(c+'.original')).write_bytes(r.content)
 print(c,len(r.content),flush=True);time.sleep(1)
