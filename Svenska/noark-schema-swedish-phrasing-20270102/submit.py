from pathlib import Path
import sys,time,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
url=BASE+'/api/translations/noark/noark5/sv/file/'
def call(method,url,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Shared cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status()
 return r
def fetch():return polib.pofile(call('GET',url,params={'format':'po'}).text)
changes=json.loads((p/'changes.json').read_text())
key=lambda e:(e.msgctxt,e.msgid)
state=p/'task.json'
if '--resume' not in sys.argv:
 if '--submit' not in sys.argv:raise SystemExit('Use --submit or --resume')
 if state.exists():raise SystemExit('Task already recorded; use --resume')
 po=fetch(); index={key(e):e for e in po if not e.obsolete}
 for c in changes:
  e=index[(c['context'],c['source'])]
  if e.fuzzy or e.msgstr not in (c['before'],c['after']):raise SystemExit('Concurrent change; review required')
  e.msgstr=c['after']
 r=call('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
 task=r.json().get('task_url')
 state.write_text(json.dumps({'task_url':task,'http':r.status_code},indent=2)+'\n')
else:task=json.loads(state.read_text()).get('task_url')
if task:
 if not task.startswith(BASE+'/api/tasks/'):raise SystemExit('Unexpected task URL')
 for _ in range(60):
  status=call('GET',task).json()
  if status.get('completed'):
   state.write_text(json.dumps({'task_url':task,'completed':True},indent=2)+'\n');break
  time.sleep(5)
 else:raise SystemExit('Task pending; resume with saved handle')
for _ in range(20):
 live=fetch(); index={key(e):e.msgstr for e in live if not e.obsolete}
 results=[index.get((c['context'],c['source']))==c['after'] for c in changes]
 if all(results):
  (p/'readback.json').write_text(json.dumps({'verified':len(results),'total':len(results)},indent=2)+'\n')
  print('Verified',len(results));break
 time.sleep(3)
else:
 (p/'readback.json').write_text(json.dumps({'verified':sum(results),'total':len(results)},indent=2)+'\n')
 raise SystemExit('Readback incomplete')
