from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
changes=json.loads((p/'changes.json').read_text())
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def save(n,j):(p/n).write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
def req(method,url,**kw):
 if not url.startswith(BASE+'/api/'):raise RuntimeError('Unexpected URL')
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  try:until=time.time()+int(r.headers.get('Retry-After','3600'))
  except ValueError:until=time.time()+3600
  cool.write_text(json.dumps({'until':until})+'\n');raise SystemExit('Rate limited')
 r.raise_for_status();return r
for c in changes:
 slug=c['component'];url=BASE+f'/api/translations/f-droid/{slug}/sv/file/'
 def fetch():return req('GET',url,params={'format':'po'} if slug=='fdroidserver' else {}).text
 if slug=='fdroidserver':
  po=polib.pofile(fetch())
  e=next(e for e in po if e.msgid==c['source'] and e.msgctxt==c['context'] and not e.obsolete)
  if e.fuzzy or e.msgstr not in (c['before'],c['after']):raise SystemExit('Concurrent change')
  e.msgstr=c['after'];data=str(po).encode()
 else:
  j=json.loads(fetch())
  if j['permissions'][c['key']] not in (c['before'],c['after']):raise SystemExit('Concurrent change')
  j['permissions'][c['key']]=c['after'];data=(json.dumps(j,ensure_ascii=False,indent=2)+'\n').encode()
 if '--submit' not in sys.argv:continue
 r=req('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po' if slug=='fdroidserver' else 'sv.json',data,'application/octet-stream')})
 save(slug+'.upload.json',r.json())
 task=r.json().get('task_url')
 if not task:raise SystemExit('No task handle')
 for _ in range(40):
  time.sleep(4);s=req('GET',task).json();save(slug+'.task.json',s)
  if s.get('completed'):break
 else:raise SystemExit('Task pending')
 time.sleep(2);back=fetch()
 if slug=='fdroidserver':
  verified=any(e.msgid==c['source'] and e.msgctxt==c['context'] and e.msgstr==c['after'] for e in polib.pofile(back))
 else:verified=json.loads(back)['permissions'][c['key']]==c['after']
 save(slug+'.readback.json',{'verified':verified})
 print(slug,'verified',verified,flush=True)
 time.sleep(3)
