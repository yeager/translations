from pathlib import Path
import sys,time,json,email.utils,hashlib
r=Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=r.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
url=BASE+'/api/translations/peach/server/sv/file/'
q=session.get(url,timeout=90)
if q.status_code==429:
 h=q.headers.get('Retry-After','3600')
 try:t=time.time()+int(h)
 except ValueError:
  try:t=email.utils.parsedate_to_datetime(h).timestamp()
  except (ValueError,TypeError):t=time.time()+3600
 cool.write_text(json.dumps({'until':t,'basis':'HTTP 429'})+'\n')
 raise SystemExit('Rate limited; cooldown recorded')
q.raise_for_status()
(r/'original.json').write_bytes(q.content)
(r/'baseline.sha256').write_text(hashlib.sha256(q.content).hexdigest()+'\n')
print('Downloaded',len(q.content),'bytes')
