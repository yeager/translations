import sys, pathlib, requests, polib, json, time, email.utils
root=pathlib.Path(__file__).parent
name,component=sys.argv[1:3]
url=f'https://hosted.weblate.org/api/translations/jasp/{component}/sv/file/'
session=requests.Session()
session.headers['Authorization']='Token '+(pathlib.Path.home()/'.config/weblate/hosted.token').read_text().strip()
def request(method,url,**kw):
 for _ in range(5):
  r=session.request(method,url,timeout=90,**kw)
  if r.status_code!=429:return r
  h=r.headers.get('Retry-After','60')
  try:d=int(h)
  except ValueError:d=max(1,int(email.utils.parsedate_to_datetime(h).timestamp()-time.time()))
  if d>60:raise RuntimeError('Rate limited; retry later')
  time.sleep(max(1,d))
 raise RuntimeError('Rate limit persists')
def index(p):return {(e.msgctxt,e.msgid):e.msgstr for e in p}
r=request('GET',url);r.raise_for_status()
live=polib.pofile(r.content.decode('utf-8-sig'))
old=polib.pofile(str(root/(component+'-live.po')))
if index(live)!=index(old):raise SystemExit('Live catalog changed; re-review')
changes=json.loads((root/(name+'-changes.json')).read_text())
targets={(c['context'],c['source']):c['target'] for c in changes}
for e in live:
 key=(e.msgctxt,e.msgid)
 if key in targets:
  if e.msgstr:raise SystemExit('Refusing to overwrite existing translation')
  e.msgstr=targets[key]
r=request('POST',url,data={'method':'translate','conflicts':'ignore'},files={'file':('sv.po',str(live).encode(),'text/x-gettext-translation')})
result={'http':r.status_code}
if r.ok and r.status_code==202:
 task=r.json().get('task_url','')
 if task.startswith('https://hosted.weblate.org/api/tasks/'):
  for _ in range(90):
   q=request('GET',task);q.raise_for_status();j=q.json()
   if j.get('completed'):result['task_result']=j.get('result');break
   time.sleep(2)
  else:result['pending']=True
if r.ok and not result.get('pending'):
 q=request('GET',url);q.raise_for_status();actual=index(polib.pofile(q.content.decode('utf-8-sig')))
 result['verified']=sum(actual.get(k)==v for k,v in targets.items())
elif not r.ok:result['error']=r.text[:500]
(root/(name+'-submission.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
