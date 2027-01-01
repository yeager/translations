from pathlib import Path
import sys,json,time
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
rows=json.loads((p/'changes.json').read_text())
component=sys.argv[1]
assert component in ('server','dev')
pending=[r for r in rows if r['component']==component]
url=f'{BASE}/api/translations/peach/{component}/sv/file/'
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
def value(d,k):
 for x in k.split('.'):d=d[x]
 return d
def setvalue(d,k,v):
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 d[parts[-1]]=v
def verified():
 live=call('GET',url).json()
 return all(value(live,r['key'])==r['after'] for r in pending)
statefile=p/f'task-{component}.json'
if verified():
 print(component,'verified');raise SystemExit
if statefile.exists():
 state=json.loads(statefile.read_text())
 if not state.get('task_url'):raise SystemExit('Prior submission has no recoverable task handle')
 task=state['task_url']
elif '--submit-new' in sys.argv:
 live=call('GET',url).json()
 for row in pending:
  old=value(live,row['key'])
  if old not in (row['before'],row['after']):raise SystemExit('Live value changed')
  setvalue(live,row['key'],row['after'])
 r=call('POST',url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',(json.dumps(live,ensure_ascii=False,indent=2)+'\n').encode(),'application/json')})
 task=r.json().get('task_url')
 statefile.write_text(json.dumps({'task_url':task,'http':r.status_code},indent=2)+'\n')
else:raise SystemExit('No recorded task; refusing to resubmit')
if task:
 if not task.startswith(BASE+'/api/tasks/'):raise SystemExit('Unexpected task URL')
 for _ in range(60):
  status=call('GET',task).json()
  if status.get('completed'):
   statefile.write_text(json.dumps({'task_url':task,'completed':True,'result':status.get('result')},ensure_ascii=False,indent=2)+'\n')
   break
  time.sleep(5)
 else:raise SystemExit('Task still pending; resume with same handle')
for _ in range(20):
 if verified():print(component,'verified');break
 time.sleep(3)
else:raise SystemExit('Readback not verified')
