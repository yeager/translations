from pathlib import Path
import requests,polib,json,time,email.utils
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
def idx(po):return {(e.msgctxt,e.msgid):(e.msgstr,e.msgid_plural,tuple(sorted(e.msgstr_plural.items()))) for e in po}
u='https://hosted.weblate.org/api/translations/jasp/jaspprophet-r/sv/file/'
r=req('GET',u);r.raise_for_status()
live=polib.pofile(r.content.decode('utf-8-sig'));old=polib.pofile(str(p/'live.po'))
if idx(live)!=idx(old):raise SystemExit('Live catalog changed; re-review')
rows=json.loads((p/'changes.json').read_text())
targets={(x['context'],x['source']):x for x in rows}
n=0
for e in live:
 x=targets.get((e.msgctxt,e.msgid))
 if x:
  assert e.msgstr==x['old'] and not e.msgid_plural
  e.msgstr=x['target'];n+=1
assert n==len(rows)
r=req('POST',u,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',(p/'focused.po').read_bytes(),'text/x-gettext-translation')})
result={'http':r.status_code,'expected':n}
if r.status_code==202:
 task=r.json().get('task_url','')
 if task.startswith('https://hosted.weblate.org/api/tasks/'):
  result['task_url']=task
  (p/'replacement-submission.json').write_text(json.dumps(result,indent=2))
  for _ in range(60):
   q=req('GET',task)
   if q.ok and q.json().get('completed'):break
   time.sleep(2)
  else:result['pending']=True
if r.ok and not result.get('pending'):
 q=req('GET',u);q.raise_for_status();actual=idx(polib.pofile(q.content.decode('utf-8-sig')))
 result['verified']=sum(actual.get(k,('',))[0]==v['target'] for k,v in targets.items())
elif not r.ok:result['error']=r.text[:300]
(p/'replacement-submission.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
