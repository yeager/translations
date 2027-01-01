from pathlib import Path
import sys,time,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/unvanquished/unvanquished/sv/file/'
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def call(method,url,**kw):
 assert url.startswith(BASE+'/api/')
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=120,**kw)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();return r
def fetch():return polib.pofile(call('GET',url,params={'format':'po'}).text)
po=fetch()
sources=['Vote failed ($1$ — $2$; $3$% needed)','Team vote failed ($1$ — $2$; $3$% needed)']
changes=[]
for e in po:
 if e.msgid not in sources:continue
 assert 'c-format' in e.flags and not e.fuzzy
 after=('Lagets omröstning' if e.msgid.startswith('Team') else 'Omröstningen')+' misslyckades ($1$ — $2$; kravet på $3$ % nåddes inte)'
 assert all(e.msgstr.count('$'+str(i)+'$')==1 for i in (1,2,3))
 changes.append({'source':e.msgid,'before':e.msgstr,'after':after})
 e.msgstr=after
assert len(changes)==2
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'candidate.po'))
if '--submit' not in sys.argv:print('Prepared',len(changes));raise SystemExit
time.sleep(2)
r=call('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
task=r.json().get('task_url')
if task:
 for _ in range(60):
  time.sleep(3);j=call('GET',task).json()
  if j.get('completed'):break
 else:raise SystemExit('Import pending; do not resubmit')
time.sleep(2)
back={e.msgid:e.msgstr for e in fetch()}
v={c['source']:back.get(c['source'])==c['after'] for c in changes}
(p/'readback.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
print('Verified',sum(v.values()),'of',len(v))
