import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=36223;BASE='https://api.crowdin.com/api/v2'
item=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'}),None)
if not item:raise SystemExit('Crowdin token missing from Secret Service')
token=item.get_secret().decode()
def req(path):
 for n in range(8):
  q=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'GET {path} HTTP {e.code}: '+e.read().decode(errors='replace')[:350])
 raise RuntimeError('retry limit '+path)
def rows(path):
 a=[];off=0
 while True:
  x=req(path+('&' if '?' in path else '?')+f'limit=500&offset={off}');part=[z.get('data',z) for z in x.get('data',[])];a.extend(part)
  if len(part)<500:return a
  off+=500;time.sleep(.4)
p=req(f'/projects/{PID}')['data'];f=rows(f'/projects/{PID}/files');pr=rows(f'/projects/{PID}/languages/sv-SE/progress')
by={int(x['fileId']):x for x in pr};summ=[];total={'phrases':{'total':0,'translated':0,'approved':0},'words':{'total':0,'translated':0,'approved':0}}
for x in pr:
 for typ in ('phrases','words'):
  for k in ('total','translated','approved'):total[typ][k]+=x[typ].get(k,0)
for x in f:
 s=by.get(int(x['id']),{});ph=s.get('phrases',{});w=s.get('words',{})
 if x.get('status')=='active' and ph.get('translated',0)<ph.get('total',0):summ.append({'id':x['id'],'path':x.get('path'),'phrases':ph,'words':w,'missing':ph.get('total',0)-ph.get('translated',0)})
out={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{k:p.get(k) for k in ('id','name','identifier','workflowId')},'files':f,'progress':pr,'aggregate':total,'activeIncomplete':summ,'activeIncompleteCount':len(summ),'missingPhrases':sum(x['missing'] for x in summ)}
(D/'project-after-status.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ('checkedAt','project','aggregate','activeIncompleteCount','missingPhrases')},ensure_ascii=False,indent=2))
