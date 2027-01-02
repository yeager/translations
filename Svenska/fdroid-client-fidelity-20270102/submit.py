from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def req(method,url,**kw):
 if not url.startswith(BASE+'/api/'):raise RuntimeError('Unexpected URL')
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  try:until=time.time()+int(r.headers.get('Retry-After','3600'))
  except ValueError:until=time.time()+3600
  cool.write_text(json.dumps({'until':until})+'\n');raise SystemExit('Rate limited')
 r.raise_for_status();return r
def save(n,j):(p/n).write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
url=BASE+'/api/translations/f-droid/f-droid/sv/file/'
def fetch():return polib.pofile(req('GET',url,params={'format':'po'}).text)
po=fetch()
changes=json.loads((p/'changes.json').read_text())
for c in changes:
 e=next(e for e in po if e.msgid==c['source'] and e.msgctxt==c['context'] and not e.obsolete)
 if e.fuzzy or e.msgstr not in (c['before'],c['after']):raise SystemExit('Concurrent change')
 e.msgstr=c['after']
if '--submit' not in sys.argv:raise SystemExit('Prepared only')
r=req('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
save('upload.json',r.json())
task=r.json()['task_url']
for _ in range(40):
 time.sleep(4);s=req('GET',task).json();save('task.json',s)
 if s.get('completed'):break
else:raise SystemExit('Task pending')
time.sleep(2);back=fetch()
verified={c['source']:any(e.msgid==c['source'] and e.msgctxt==c['context'] and e.msgstr==c['after'] for e in back) for c in changes}
save('readback.json',verified)
print('Verified',sum(verified.values()),'of',len(changes))
