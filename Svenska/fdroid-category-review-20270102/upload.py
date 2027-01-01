from pathlib import Path
import sys,json,time
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Weblate cooldown active')
changes=json.loads((p/'changes.json').read_text())
live=json.loads(download('f-droid','website'))
source=json.loads(download('f-droid','website','en'))
for c in changes:
 k=c['key'].split('.',1)[1]
 if source['app_categories'].get(k)!=c['source']:raise RuntimeError('Source changed: '+k)
 if live['app_categories'][k] not in (c['before'],c['after']):raise RuntimeError('Live text changed: '+k)
 live['app_categories'][k]=c['after']
data=(json.dumps(live,ensure_ascii=False,indent=2)+'\n').encode()
if '--submit' not in sys.argv:
 print('Prepared only');raise SystemExit
r=session.post(BASE+'/api/translations/f-droid/website/sv/file/',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',data,'application/json')},timeout=120)
result={'status':r.status_code,'retry_after':r.headers.get('Retry-After')}
try:result['response']=r.json()
except ValueError:pass
(p/'upload-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
if r.status_code==429:
 try:delay=int(r.headers.get('Retry-After','3600'))
 except ValueError:delay=3600
 cool.write_text(json.dumps({'until':time.time()+delay})+'\n')
 raise SystemExit('Rate limited; cooldown recorded')
r.raise_for_status()
print('HTTP',r.status_code)
if r.status_code==202:
 task=result['response'].get('task_url','')
 if not task.startswith(BASE+'/api/tasks/'):raise RuntimeError('Unexpected task URL')
 for _ in range(24):
  time.sleep(3)
  q=session.get(task,timeout=60)
  if q.status_code==429:
   try:delay=int(q.headers.get('Retry-After','3600'))
   except ValueError:delay=3600
   cool.write_text(json.dumps({'until':time.time()+delay})+'\n')
   raise SystemExit('Task polling rate limited; inspect task before retrying')
  q.raise_for_status()
  status=q.json()
  (p/'task-status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
  if status.get('completed'):break
 else:print('Task still pending')
if r.ok:
 time.sleep(1)
 back=json.loads(download('f-droid','website'))
 verified={c['key']:back['app_categories'][c['key'].split('.',1)[1]]==c['after'] for c in changes}
 (p/'readback.json').write_text(json.dumps(verified,indent=2)+'\n')
 print('Verified',sum(verified.values()),'of',len(verified))
