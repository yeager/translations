import json,time,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=36223;BASE='https://api.crowdin.com/api/v2';tok=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def get(path):
 h={'Authorization':'Bearer '+tok,'Accept':'application/json','User-Agent':'l10n-review'}
 q=urllib.request.Request(BASE+path,headers=h)
 with urllib.request.urlopen(q,timeout=60) as r:return json.loads(r.read())
def rows(path):
 out=[];off=0
 while True:
  x=get(path+('&' if '?' in path else '?')+f'limit=500&offset={off}');part=[a.get('data',a) for a in x.get('data',[])];out.extend(part)
  if len(part)<500:return out
  off+=500;time.sleep(.4)
project=get(f'/projects/{PID}')['data'];files=rows(f'/projects/{PID}/files');progress=rows(f'/projects/{PID}/languages/sv-SE/progress')
by={int(x['fileId']):x for x in progress}
summary=[]
for f in files:
 p=by.get(int(f['id']))
 if p:
  total=p['phrases']['total']; translated=p['phrases']['translated']
  if translated<total and f.get('status')=='active':summary.append({'fileId':f['id'],'name':f.get('name'),'path':f.get('path'),'branchId':f.get('branchId'),'status':f.get('status'),'workflowId':f.get('workflowId'),'phrases':p['phrases'],'words':p['words'],'translationProgress':p.get('translationProgress')})
D.joinpath('next-components-live.json').write_text(json.dumps({'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{k:project.get(k) for k in ('id','name','identifier','visibility','workflowId')},'filesTotal':len(files),'progressTotal':len(progress),'incompleteActive':summary,'files':files,'progress':progress},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':{'name':project.get('name'),'identifier':project.get('identifier'),'visibility':project.get('visibility'),'workflowId':project.get('workflowId')},'filesTotal':len(files),'incompleteActiveCount':len(summary),'next':summary[:20]},ensure_ascii=False,indent=2))
