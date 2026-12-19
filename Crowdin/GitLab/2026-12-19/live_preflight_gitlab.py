import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=288872;FID=16;BASE='https://api.crowdin.com/api/v2';token=next(i.get_secret().decode() for i in secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
def req(path):
 for n in range(8):
  q=urllib.request.Request(BASE+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r).get('data')
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'{path} HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
 raise RuntimeError('retry limit '+path)
project=req(f'/projects/{PID}');files=req(f'/projects/{PID}/files?limit=500');files=[x.get('data',x) for x in files];file=next(x for x in files if int(x['id'])==FID);progress=req(f'/projects/{PID}/languages/sv-SE/progress?limit=500');progress=[x.get('data',x) for x in progress];p=next(x for x in progress if int(x['fileId'])==FID)
rep={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{k:project.get(k) for k in ['id','name','identifier','sourceLanguageId','targetLanguageIds','workflowId']},'component':{k:file.get(k) for k in ['id','name','path','status','type','revision','workflowId']},'swedishStats':p,'componentCount':len(files)}
if file.get('status')!='active' or file.get('workflowId') is not None or project.get('workflowId') is not None:raise SystemExit('component or project workflow is locked')
json.dump(rep,open(D/'preupload-live-state.json','w'),ensure_ascii=False,indent=2);print(json.dumps(rep,ensure_ascii=False,indent=2))
