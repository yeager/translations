from pathlib import Path
import sys,json,time,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/pypa/packaging-python-org/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def call(method,url,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Shared cooldown active')
 for delay in (0,3,10,20,45):
  if delay:time.sleep(delay)
  r=session.request(method,url,timeout=120,**kw)
  if method!='GET' or r.status_code not in (502,503,504):break
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();return r
def fetch():return polib.pofile(call('GET',url,params={'format':'po'}).text)
source_prefix='Ideally, custom build scripts should not even attempt'
before='Idealiskt bör egna byggskript inte ens försöka ansluta till internet om det inte uttryckligen begärs.'
after='Anpassade byggskript bör helst inte ens försöka ansluta till internet om det inte uttryckligen begärs.'
po=fetch()
es=[e for e in po if e.msgid.startswith(source_prefix) and not e.obsolete]
assert len(es)==1
e=es[0]
if not e.msgstr.startswith((before,after)):raise SystemExit('Live value changed')
if e.msgstr.startswith(after):
 (p/'readback.json').write_text(json.dumps({'verified':True,'target':after},ensure_ascii=False,indent=2)+'\n')
 print('Verified live');raise SystemExit
e.msgstr=e.msgstr.replace(before,after,1)
(p/'changes.json').write_text(json.dumps({'source':e.msgid,'before':before,'after':after},ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata=po.metadata;q.append(e);q.save(str(p/'focused.po'))
(p/'focused.txt').write_text(after+'\n')
po.save(str(p/'candidate.po'))
if '--submit' not in sys.argv and '--resume' not in sys.argv:print('Prepared');raise SystemExit
state=p/'task.json'
if state.exists():
 task=json.loads(state.read_text()).get('task_url')
elif '--submit' in sys.argv:
 r=call('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
 task=r.json().get('task_url')
 state.write_text(json.dumps({'task_url':task,'http':r.status_code},indent=2)+'\n')
else:raise SystemExit('No recorded task')
if task:
 if not task.startswith(BASE+'/api/tasks/'):raise SystemExit('Unexpected task URL')
 for _ in range(60):
  status=call('GET',task).json()
  if status.get('completed'):
   state.write_text(json.dumps({'task_url':task,'completed':True},indent=2)+'\n');break
  time.sleep(5)
 else:raise SystemExit('Task pending; resume with saved handle')
for _ in range(20):
 live=fetch()
 if any(x.msgid.startswith(source_prefix) and x.msgstr.startswith(after) for x in live):
  (p/'readback.json').write_text(json.dumps({'verified':True,'target':after},ensure_ascii=False,indent=2)+'\n')
  print('Verified live');break
 time.sleep(3)
else:raise SystemExit('Readback not verified')
