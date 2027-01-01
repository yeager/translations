from pathlib import Path
import sys,time,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/easyeffects/main/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def call(method,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();return r
def fetch():return polib.pofile(call('GET',params={'format':'po'}).text)
source='Quit Easy Effects. Useful when running in service mode.'
before='Avsluta Easy Effects. Användbart när programmet körs som tjänst.'
after='Avsluta Easy Effects. Användbart om programmet körs i tjänsteläge.'
po=fetch()
entries=[e for e in po if e.msgid==source and not e.obsolete]
assert len(entries)==1
e=entries[0]
if e.msgstr==after:print('Already verified');raise SystemExit
assert e.msgstr==before and not e.fuzzy
e.msgstr=after
po.save(str(p/'candidate.po'))
(p/'changes.json').write_text(json.dumps([{'source':source,'before':before,'after':after}],ensure_ascii=False,indent=2)+'\n')
if '--submit' not in sys.argv:print('Prepared');raise SystemExit
time.sleep(2)
r=call('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
task=r.json().get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(3);q=session.get(task,timeout=60);q.raise_for_status()
  if q.json().get('completed'):break
 else:raise SystemExit('Pending import; do not resubmit')
time.sleep(2)
back=fetch()
ok=any(e.msgid==source and e.msgstr==after for e in back)
(p/'readback.json').write_text(json.dumps({'verified':ok},indent=2)+'\n')
assert ok
print('Verified')
