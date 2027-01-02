from pathlib import Path
import sys,json,time,email.utils
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def call(method,url,**kw):
 if not url.startswith(BASE+'/api/'):raise ValueError('Unexpected URL')
 if cool.exists() and json.loads(cool.read_text()).get('until',0)>time.time():raise SystemExit('Shared cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  h=r.headers.get('Retry-After','3600')
  try:until=time.time()+int(h)
  except ValueError:
   try:until=email.utils.parsedate_to_datetime(h).timestamp()
   except (ValueError,TypeError):until=time.time()+3600
  cool.write_text(json.dumps({'until':until})+'\n');raise SystemExit('Rate limited')
 r.raise_for_status();return r
url=BASE+'/api/translations/peach/dev/sv/file/'
original=json.loads((p/'dev.sv.json').read_text())
candidate=json.loads((p/'dev.candidate.json').read_text())
live=call('GET',url).json()
if live!=original:raise SystemExit('Live catalog changed; rebase required')
time.sleep(2)
r=call('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',(p/'dev.candidate.json').read_bytes(),'application/json')})
out={'http':r.status_code}
task=r.json().get('task_url')
if task:
 if task.startswith('/'):task=BASE+task
 out['task_url']=task
(p/'readback.json').write_text(json.dumps(out,indent=2)+'\n')
if task:
 for _ in range(60):
  time.sleep(2);j=call('GET',task).json()
  if j.get('completed'):break
 else:raise SystemExit('Task pending; do not resubmit')
time.sleep(2)
back=call('GET',url).json()
out['full_candidate_matches']=back==candidate
(p/'readback.json').write_text(json.dumps(out,indent=2)+'\n')
assert back==candidate
print('Full catalog verified')
