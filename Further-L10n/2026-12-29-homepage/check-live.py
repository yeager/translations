from pathlib import Path
from urllib.request import urlopen
from datetime import datetime,timezone
import json
p=Path(__file__).resolve().parent
result={'checked_at_utc':datetime.now(timezone.utc).isoformat()}
for lang in ['en','sv']:
 with urlopen(f'https://raw.githubusercontent.com/gethomepage/homepage/dev/public/locales/{lang}/common.json',timeout=30) as r:current=json.load(r)
 result[lang+'_matches_snapshot']=current==json.loads((p/f'upstream/public/locales/{lang}/common.json').read_text())
(p/'qa/live-status.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
