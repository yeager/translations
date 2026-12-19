import json,time,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=158883;BASE='https://api.crowdin.com/api/v2';token=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def req(path):
 r=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(r,timeout=60) as f:return json.load(f)
def page(path):
 out=[];off=0
 while True:
  x=req(path+('&' if '?' in path else '?')+f'limit=500&offset={off}');rows=[a.get('data',a) for a in x.get('data',[])];out.extend(rows)
  if len(rows)<500:return out
  off+=500
files=page(f'/projects/{PID}/files');progress=page(f'/projects/{PID}/languages/sv-SE/progress');proj=req(f'/projects/{PID}').get('data',{})
current=next(x for x in progress if x.get('fileId')==1);file=next(x for x in files if x.get('id')==1)
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'projectId':PID,'project':proj.get('name'),'componentList':[{'id':x.get('id'),'name':x.get('name'),'path':x.get('path'),'status':x.get('status'),'workflowId':x.get('workflowId')} for x in files],'currentComponent':{'id':file.get('id'),'name':file.get('name'),'path':file.get('path'),'status':file.get('status'),'workflowId':file.get('workflowId'),'swedishProgress':current},'downloadCompleteSourceAgain':False}
(D/'component-before-live-new-batch-024.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'checkedAt':report['checkedAt'],'project':report['project'],'files':len(files),'component':report['currentComponent']},ensure_ascii=False))
