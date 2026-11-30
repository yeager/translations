import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/jira-main/2026-11-29')
props=json.load(open(base/'proposed-translations.json'));corrections={p['stringId'] for p in props if p['decision']=='quality-correction'};retained={p['stringId'] for p in props if p['decision']=='retain-existing'}
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d):(base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
receipts=json.load(open(base/'upload-receipts.json')) if (base/'upload-receipts.json').exists() else []
known={x['stringId']:x for x in receipts}
# Reconcile earlier successful posts before resuming; never duplicate them.
for p in props:
 if p['decision']=='retain-existing':continue
 rows=req(f"/projects/159/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 matches=[x for x in rows if x.get('text')==p['translation']]
 if matches:
  hit=matches[-1]; item={'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':hit['id'],'kind':p['decision']}
  if item['stringId'] not in known:receipts.append(item);known[item['stringId']]=item
  time.sleep(.25);continue
 if p['decision']=='quality-correction':
  if not any(x.get('text')=='Fortsätt' for x in rows):raise SystemExit('original TM entry missing '+str(p['stringId']))
 elif rows:raise SystemExit('unexpected translation appeared '+str(p['stringId']))
 # Existing TM suggestion is owned by another translator and cannot be deleted by this token.
 body={'stringId':p['stringId'],'languageId':'sv','text':p['translation']};row=req('/projects/159/translations','POST',body).get('data',{})
 item={'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':row.get('id'),'kind':p['decision']}
 receipts.append(item);known[item['stringId']]=item;save('upload-receipts.json',receipts)
 print('uploaded',p['decision'],p['stringId'],row.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/159/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];matches=[x for x in rows if x.get('text')==p['translation']]
 if not matches:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':matches[-1]['id'],'kind':p['decision']});time.sleep(.25)
save('verified-translations.json',verified)
pr=req('/projects/159/branches/851/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=[]
for fid in [853,855]:qa += req(f"/projects/159/qa-checks?languageIds=sv&fileId={fid}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
for fid in [853,855]:
 now=req(f"/projects/159/approvals?fileId={fid}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in now}!={x['id'] for x in json.load(open(base/'pre-upload-approvals.json'))[str(fid)]}:raise SystemExit('approval state changed '+str(fid))
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'QA',len(qa),'approval counts',json.dumps({k:len(v) for k,v in json.load(open(base/'pre-upload-approvals.json')).items()}),flush=True)
