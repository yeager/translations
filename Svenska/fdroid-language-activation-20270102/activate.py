from pathlib import Path
import sys,json,time
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def req(method,path,**kw):
 if not path.startswith(BASE+'/api/'):raise RuntimeError('Unexpected URL')
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,path,timeout=120,**kw)
 if r.status_code==429:
  try:until=time.time()+int(r.headers.get('Retry-After','3600'))
  except ValueError:until=time.time()+3600
  cool.write_text(json.dumps({'until':until})+'\n')
  raise SystemExit('Rate limited')
 return r
def save(name,j):(p/name).write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
for slug in ['website-docs','website-pages']:
 url=BASE+f'/api/translations/f-droid/{slug}/sv/'
 r=req('GET',url)
 if r.ok:print(slug,'already exists',flush=True);continue
 if r.status_code!=404:print(slug,'GET',r.status_code,flush=True);break
 if '--submit' not in sys.argv:print(slug,'missing',flush=True);continue
 time.sleep(2)
 r=req('POST',BASE+f'/api/components/f-droid/{slug}/translations/',json={'language_code':'sv'})
 try:body=r.json()
 except ValueError:body={'detail':r.text[:300]}
 save(slug+'.json',{'status':r.status_code,'response':body})
 print(slug,'create',r.status_code,flush=True)
 if not r.ok:
  print(str(body)[:350],flush=True);time.sleep(3);continue
 task=body.get('task_url')
 if task:
  for _ in range(40):
   time.sleep(4);q=req('GET',task)
   if not q.ok:print('task HTTP',q.status_code,flush=True);break
   j=q.json();save(slug+'.task.json',j)
   if j.get('completed'):
    print(slug,'task completed',flush=True);break
  else:raise SystemExit('Task pending')
 time.sleep(4)
