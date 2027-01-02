from pathlib import Path
import sys,json,time
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
changes=json.loads((p/'changes.json').read_text())
def ptr(obj,key):
 parts=key[1:].split('/')
 for k in parts[:-1]:obj=obj[k]
 return obj,parts[-1]
def save(name,obj):
 (p/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
for slug in sorted({c['component'] for c in changes}):
 group=[c for c in changes if c['component']==slug]
 en=json.loads(download('f-droid',slug,'en'));time.sleep(2)
 sv=json.loads(download('f-droid',slug));time.sleep(2)
 for c in group:
  a,k=ptr(en,c['key']);b,l=ptr(sv,c['key'])
  if a[k]!=c['source'] or b[l] not in (c['before'],c['after']):
   raise RuntimeError('Concurrent change: '+c['key'])
  b[l]=c['after']
 data=(json.dumps(sv,ensure_ascii=False,indent=2)+'\n').encode()
 (p/(slug+'.merged.json')).write_bytes(data)
 if '--submit' not in sys.argv:continue
 r=session.post(BASE+f'/api/translations/f-droid/{slug}/sv/file/',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',data,'application/json')},timeout=120)
 result={'status':r.status_code,'retry_after':r.headers.get('Retry-After')}
 try:result['response']=r.json()
 except ValueError:pass
 save(slug+'.upload.json',result)
 print(slug,'HTTP',r.status_code,flush=True)
 if r.status_code!=202:break
 task=result['response'].get('task_url','')
 if not task.startswith(BASE+'/api/tasks/'):raise RuntimeError('Unexpected task URL')
 for _ in range(30):
  time.sleep(4)
  q=session.get(task,timeout=60)
  if q.status_code==429:
   print('Rate limited',q.headers.get('Retry-After'),flush=True);break
  q.raise_for_status()
  status=q.json();save(slug+'.task.json',status)
  if status.get('completed'):break
 else:print('Task pending',flush=True)
 time.sleep(2)
 back=json.loads(download('f-droid',slug))
 verified={c['key']:ptr(back,c['key'])[0][ptr(back,c['key'])[1]]==c['after'] for c in group}
 save(slug+'.readback.json',verified)
 print('Verified',sum(verified.values()),'of',len(group),flush=True)
 time.sleep(3)
