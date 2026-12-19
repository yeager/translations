import json,time,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=36223;BASE='https://api.crowdin.com/api/v2';tok=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def get(path):
 q=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+tok,'Accept':'application/json','User-Agent':'l10n-review'})
 with urllib.request.urlopen(q,timeout=60) as r:return json.loads(r.read())
def rows(path):
 out=[];off=0
 while True:
  x=get(path+('&' if '?' in path else '?')+f'limit=500&offset={off}');part=[a.get('data',a) for a in x.get('data',[])];out.extend(part)
  if len(part)<500:return out
  off+=500;time.sleep(.4)
p=get(f'/projects/{PID}')['data'];files=rows(f'/projects/{PID}/files');progress=rows(f'/projects/{PID}/languages/sv-SE/progress');by={int(x['fileId']):x for x in progress}
active=[]
for f in files:
 x=by.get(int(f['id']))
 if x and f.get('status')=='active' and int(x['phrases']['translated'])<int(x['phrases']['total']):active.append({'id':f['id'],'path':f['path'],'phrases':x['phrases'],'words':x['words'],'missing':int(x['phrases']['total'])-int(x['phrases']['translated'])})
summary={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{k:p.get(k) for k in ('id','name','identifier','visibility','workflowId')},'filesTotal':len(files),'totalPhrases':sum(int(x['phrases']['total']) for x in progress),'translatedPhrases':sum(int(x['phrases']['translated']) for x in progress),'missingPhrases':sum(int(x['phrases']['total'])-int(x['phrases']['translated']) for x in progress),'totalWords':sum(int(x['words']['total']) for x in progress),'translatedWords':sum(int(x['words']['translated']) for x in progress),'activeIncompleteCount':len(active),'activeIncompleteFiles':active}
(D/'project-after-release-grids.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='activeIncompleteFiles'},ensure_ascii=False,indent=2))
