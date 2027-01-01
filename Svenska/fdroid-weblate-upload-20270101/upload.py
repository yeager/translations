"""Upload reviewed complete JSON files, preserving unrelated live translations."""
from pathlib import Path
import json,time,sys,email.utils,requests,os
root=Path(__file__).resolve().parent
statefile=root/'upload-state.json'
BASE='https://hosted.weblate.org'
EARLIEST=1798795463.6103098
SLUGS=('website','website-tutorials')
def read(p):return json.loads(p.read_text())
def flatten(d,k=()):
 if isinstance(d,dict):
  for key,val in d.items():yield from flatten(val,k+(key,))
 else:yield k,d
def put(d,k,v):
 for part in k[:-1]:d=d.setdefault(part,{})
 d[k[-1]]=v
def merge(base,target,source,live,live_source):
 b,t,s,l,ls=map(lambda d:dict(flatten(d)),(base,target,source,live,live_source))
 delta={k:v for k,v in t.items() if k not in b or b[k]!=v}
 result=json.loads(json.dumps(live))
 conflicts=[]
 for k,v in delta.items():
  if k not in s or k not in ls or ls[k]!=s[k]:
   conflicts.append('.'.join(k)+': source changed or missing');continue
  if k in l and l[k]==v:continue
  if (k in b and (k not in l or l[k]!=b[k])) or (k not in b and k in l and l[k]):
   conflicts.append('.'.join(k)+': live translation changed');continue
  put(result,k,v)
 return result,delta,conflicts
def save(state):
 tmp=statefile.with_suffix('.tmp');tmp.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n');tmp.replace(statefile)
def retry_seconds(h):
 try:return max(1,float(h))
 except (TypeError,ValueError):
  try:return max(1,email.utils.parsedate_to_datetime(h).timestamp()-time.time())
  except (TypeError,ValueError,AttributeError):return 3600
def request(method,url,**kw):
 if not url.startswith(BASE+'/api/'):raise ValueError('Unexpected URL')
 r=session.request(method,url,timeout=90,**kw)
 if r.status_code==429:
  state['not_before']=time.time()+retry_seconds(r.headers.get('Retry-After'))
  state['status']='rate-limited';save(state);raise SystemExit(75)
 if r.status_code>=500:
  state['not_before']=time.time()+600;state['status']='server-error';save(state);raise SystemExit(75)
 if not r.ok:
  state['status']='http-error';state['http']=r.status_code;save(state)
  try: print('Weblate error:',r.json())
  except ValueError: print('Weblate HTTP error:',r.status_code)
  raise SystemExit(1)
 return r
def file_url(slug,lang):
 return f'{BASE}/api/translations/f-droid/{slug}/{lang}/file/'
def getfile(slug,lang):
 return request('GET',file_url(slug,lang)).json()
def main():
 global session,state
 state=read(statefile) if statefile.exists() else {}
 state.pop('http',None)
 if time.time()<max(EARLIEST,state.get('not_before',0)):
  print('Waiting for rate-limit window');raise SystemExit(75)
 tokenpath=Path.home()/'.config/weblate/hosted.token'
 if tokenpath.stat().st_mode & 0o077:raise SystemExit('Credential file permissions are too broad')
 session=requests.Session()
 session.headers['Authorization']='Token '+tokenpath.read_text().strip()
 state.setdefault('components',{})
 for slug in SLUGS:
  rec=state['components'].setdefault(slug,{})
  base=read(root/(slug+'.baseline.json'));target=read(root/(slug+'.target.json'));source=read(root/(slug+'.source.json'))
  live=getfile(slug,'sv');live_source=getfile(slug,'en')
  merged,delta,conflicts=merge(base,target,source,live,live_source)
  if conflicts:
   rec.update(status='conflict',conflicts=conflicts);save(state);continue
  actual=dict(flatten(live))
  if all(actual.get(k)==v for k,v in delta.items()):
   rec.update(status='verified',changes=len(delta));save(state);continue
  payload=json.dumps(merged,ensure_ascii=False,indent=4).encode()
  # Record intent before posting. On interruption, the next run reads back first.
  rec.update(status='uploading',changes=len(delta));save(state)
  response=request('POST',file_url(slug,'sv'),data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',payload,'application/json')})
  rec.update(http=response.status_code);save(state)
  if response.status_code==202:
   task=response.json().get('task_url','')
   if not task.startswith(BASE+'/api/tasks/'):raise SystemExit(1)
   rec['task_url']=task;save(state)
   for _ in range(60):
    taskstate=request('GET',task).json()
    if taskstate.get('completed'):
     rec['task_result']=taskstate.get('result',{})
     break
    time.sleep(2)
   else:
    rec['status']='pending-readback';save(state);raise SystemExit(75)
  reread=dict(flatten(getfile(slug,'sv')))
  mismatches={k:v for k,v in delta.items() if reread.get(k)!=v}
  if mismatches and slug=='website' and (root/'protected-suggestion.json').exists():
   suggestion=read(root/'protected-suggestion.json')
   key=tuple(suggestion['context'].split('.'))
   if mismatches=={key:suggestion['target']}:
    url=BASE+'/api/units/'+str(suggestion['unit_id'])+'/suggestions/'
    items=request('GET',url).json().get('results',[])
    if any(x.get('id')==suggestion['suggestion_id'] and x.get('target')==[suggestion['target']] for x in items):
     rec.update(status='verified-with-suggestion',suggestion_id=suggestion['suggestion_id']);save(state);continue
  if mismatches:
   rec['status']='readback-mismatch';save(state);continue
  rec['status']='verified';save(state)
 state['status']='verified' if all(state['components'].get(s,{}).get('status') in ('verified','verified-with-suggestion') for s in SLUGS) else 'conflict'
 save(state)
 if state['status']!='verified':raise SystemExit(1)
 print('Both components verified; protected translations may have a verified suggestion')
if __name__=='__main__':
 if '--self-test' in sys.argv:
  for slug in SLUGS:
   b,t,s=[read(root/(slug+'.'+n+'.json')) for n in ('baseline','target','source')]
   merged,delta,conflicts=merge(b,t,s,b,s)
   assert not conflicts and dict(flatten(merged))==dict(flatten(t))
   key=next(k for k,v in dict(flatten(t)).items() if dict(flatten(b)).get(k)!=v)
   altered=json.loads(json.dumps(b));put(altered,key,'concurrent change')
   assert merge(b,t,s,altered,s)[2]
   changed_source=json.loads(json.dumps(s));put(changed_source,key,'changed source')
   assert merge(b,t,s,b,changed_source)[2]
   print(slug,'planned changes',len(delta))
 else:
  try:main()
  except requests.RequestException:
   state['not_before']=time.time()+600;state['status']='network-error';save(state)
   raise SystemExit(75)
