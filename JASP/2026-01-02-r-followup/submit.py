from pathlib import Path
import requests,polib,json,time,email.utils,sys
p=Path(__file__).parent
s=requests.Session()
s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
def req(method,url,**kw):
 for _ in range(5):
  r=s.request(method,url,timeout=90,**kw)
  if r.status_code!=429:return r
  h=r.headers.get('Retry-After','60')
  try:d=int(h)
  except ValueError:d=int(email.utils.parsedate_to_datetime(h).timestamp()-time.time())
  if d>60:raise RuntimeError('Rate limited; retry later')
  time.sleep(max(1,d))
 raise RuntimeError('Rate limit persists')
def idx(po):return {(e.msgctxt,e.msgid):e.msgstr for e in po}
changes=json.loads((p/'changes.json').read_text())
results={}
for c,rows in changes.items():
 if len(sys.argv)>1 and c not in sys.argv[1:]:continue
 u=f'https://hosted.weblate.org/api/translations/jasp/{c}/sv/file/'
 r=req('GET',u);r.raise_for_status();live=polib.pofile(r.content.decode('utf-8-sig'))
 old=polib.pofile(str(p/(c+'-refreshed.po' if (p/(c+'-refreshed.po')).exists() else c+'-live.po')))
 if idx(live)!=idx(old):results[c]={'status':'changed; needs review'};continue
 targets={(x['context'],x['source']):x['target'] for x in rows if not idx(old).get((x['context'],x['source']))}
 found=0
 for e in live:
  k=(e.msgctxt,e.msgid)
  if k in targets:
   if e.msgstr:raise RuntimeError('Refusing overwrite')
   e.msgstr=targets[k];found+=1
 if found!=len(targets):raise RuntimeError('Missing source')
 r=req('POST',u,data={'method':'translate','conflicts':'ignore'},files={'file':('sv.po',str(live).encode(),'text/x-gettext-translation')})
 res={'http':r.status_code,'expected':found}
 if r.status_code==202:
  task=r.json().get('task_url','')
  if task.startswith('https://hosted.weblate.org/api/tasks/'):
   res['task_url']=task
   (p/'submission.json').write_text(json.dumps({**results,c:res},indent=2))
   for _ in range(60):
    q=req('GET',task)
    if q.ok and q.json().get('completed'):break
    time.sleep(2)
   else:res['pending']=True
 if r.ok and not res.get('pending'):
  q=req('GET',u);q.raise_for_status();actual=idx(polib.pofile(q.content.decode('utf-8-sig')))
  res['verified']=sum(actual.get(k)==v for k,v in targets.items())
 elif not r.ok:res['error']=r.text[:300]
 results[c]=res
 (p/(c+'-retry.json')).write_text(json.dumps(res,indent=2)+'\n')
 print(c,res,flush=True)
