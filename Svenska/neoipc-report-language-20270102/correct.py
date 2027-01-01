from pathlib import Path
import sys,time,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/neoipc/neoipc-app/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def call(method,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 
 if not r.ok:
  (p/'upload-error.txt').write_text(r.text[:4000])
 r.raise_for_status();return r
def fetch():return polib.pofile(call('GET',params={'format':'po'}).text)
baseline=polib.pofile(str(p/'live.po'))
fixes={}
replacements={
 "Leave blank to use this app's language if the report is available in it, and English otherwise.":"Lämna tomt för att använda appens språk om rapporten finns på det språket. Annars används engelska.",
 "(this app's language if available, otherwise English)":"(appens språk om det finns tillgängligt, annars engelska)",
}

for e in baseline:
 if e.msgid in replacements and not e.obsolete:fixes[e.msgid]=(e.msgstr,replacements[e.msgid])
assert len(fixes)==2

po=fetch();changes=[]
for e in po:
 if e.msgid not in fixes or e.obsolete:continue
 before,after=fixes[e.msgid]
 assert e.msgstr==before, 'Live translation changed'
 changes.append({'source':e.msgid,'before':before,'after':after});e.msgstr=after
 e.flags=[f for f in e.flags if f!='fuzzy']
assert len(changes)==len(fixes)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'candidate.po'))
q=polib.POFile();q.metadata=po.metadata
for e in po:
 if e.msgid in fixes and not e.obsolete:q.append(e)
q.save(str(p/'focused.po'));(p/'focused.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
if '--submit' not in sys.argv:print('Prepared',len(changes));raise SystemExit
time.sleep(2)
r=call('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
task=r.json().get('task_url')
if task:
 assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(3);s=session.get(task,timeout=60);s.raise_for_status()
  if s.json().get('completed'):break
 else:raise SystemExit('Pending import; do not resubmit')
time.sleep(2)
back={e.msgid:e.msgstr for e in fetch() if not e.obsolete}
result=[back.get(c['source'])==c['after'] for c in changes]
(p/'readback.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result)
print('Verified',sum(result))
