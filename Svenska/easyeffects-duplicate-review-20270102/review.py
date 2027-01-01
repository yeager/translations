from pathlib import Path
import sys,time,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/easyeffects/main/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def request(method,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Shared cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();return r
def fetch():return polib.pofile(request('GET',params={'format':'po'}).text)
source='%1 effect has been duplicated.'
target='Effekten %1 har duplicerats.'
po=fetch()
entries=[e for e in po if e.msgid==source and not e.obsolete]
assert len(entries)==1
e=entries[0]
if e.msgstr==target:print('Already translated');raise SystemExit
assert not e.msgstr and not e.msgid_plural and not e.fuzzy
e.msgstr=target
(p/'changes.json').write_text(json.dumps({'source':source,'before':'','after':target},ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'candidate.po'))
q=polib.POFile();q.metadata=po.metadata;q.append(e);q.save(str(p/'focused.po'))
(p/'focused.txt').write_text(target+'\n')
if '--submit' not in sys.argv:print('Prepared');raise SystemExit
time.sleep(2)
response=request('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
task=response.json().get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(3)
  status=session.get(task,timeout=60);status.raise_for_status()
  if status.json().get('completed'):break
 else:raise SystemExit('Import still running')
for _ in range(20):
 live=fetch()
 if any(e.msgid==source and e.msgstr==target for e in live):break
 time.sleep(3)
result=[e.msgstr for e in live if e.msgid==source and not e.obsolete]
(p/'readback.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
assert result==[target]
print('Verified',source)
