from pathlib import Path
import sys,time,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/hypha/hypha-core/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def request(method,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Shared cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();return r
def fetch():return polib.pofile(request('GET',params={'format':'po'}).text)
fixes={
 'Staff is set to alter archive':('Personalen har behörighet att ändra arkivstatus','Personalen har behörighet att arkivera och avarkivera ansökningar'),
 'Staff Admin is set to alter archive':('Personaladministratören har behörighet att ändra arkivstatus','Personaladministratören har behörighet att arkivera och avarkivera ansökningar'),
}
po=fetch();changes=[]
for e in po:
 if e.msgid not in fixes or e.obsolete:continue
 before,after=fixes[e.msgid]
 if e.msgstr==after:continue
 assert e.msgstr==before and not e.fuzzy and not e.msgid_plural
 changes.append({'source':e.msgid,'before':before,'after':after});e.msgstr=after
if not changes:print('Already translated');raise SystemExit
assert len(changes)==2
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'candidate.po'))
q=polib.POFile();q.metadata=po.metadata
for e in po:
 if e.msgid in fixes:q.append(e)
q.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
if '--submit' not in sys.argv:print('Prepared',len(changes));raise SystemExit
time.sleep(2)
response=request('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
task=response.json().get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(3);s=session.get(task,timeout=60);s.raise_for_status()
  if s.json().get('completed'):break
 else:raise SystemExit('Import still running')
for _ in range(20):
 live=fetch()
 found={e.msgid:e.msgstr for e in live if e.msgid in fixes and not e.obsolete}
 if found=={k:v[1] for k,v in fixes.items()}:break
 time.sleep(3)
else:raise SystemExit('Readback not verified')
(p/'readback.json').write_text(json.dumps(found,ensure_ascii=False,indent=2)+'\n')
print('Verified',len(found))
