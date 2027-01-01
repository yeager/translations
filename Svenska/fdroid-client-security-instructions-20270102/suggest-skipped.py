from pathlib import Path
import sys,json,time
from lxml import etree
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
c=next(c for c in json.loads((p/'changes.json').read_text()) if c['key']=='menu_add_repo')
raw=download('f-droid','f-droid')
node=etree.fromstring(raw).xpath('./string[@name=$k]',k=c['key'])[0]
if node.text==c['after']:print('Already accepted');raise SystemExit
assert node.text==c['before'] and raw.count(c['before'].encode())==1
raw=raw.replace(c['before'].encode(),c['after'].encode(),1)
if '--submit' not in sys.argv:print('One pending');raise SystemExit
r=session.post(BASE+'/api/translations/f-droid/f-droid/sv/file/',data={'method':'suggest'},files={'file':('sv.xml',raw,'application/xml')},timeout=120)
if r.status_code==429:
 cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
 raise SystemExit('Rate limited')
r.raise_for_status()
j=r.json();(p/'suggest-upload.json').write_text(json.dumps(j,indent=2)+'\n')
if r.status_code==202:
 task=j['task_url'];assert task.startswith(BASE+'/api/tasks/')
 for _ in range(60):
  time.sleep(2);q=session.get(task,timeout=60);q.raise_for_status();s=q.json()
  (p/'suggest-task.json').write_text(json.dumps(s,indent=2)+'\n')
  if s.get('completed'):break
 else:raise SystemExit('Pending')
q=session.get(BASE+'/api/units/2473504/suggestions/',timeout=60);q.raise_for_status()
ok=any(c['after'] in v.get('target',[]) for v in q.json().get('results',[]))
(p/'suggest-readback.json').write_text(json.dumps({'menu_add_repo':ok},indent=2)+'\n')
assert ok
print('Suggestion verified')
