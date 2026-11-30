import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/jira-main/2026-11-29');batch=Path('original/batches/jira-main-preupload-current-20261129-150056')
props=json.load(open(base/'proposed-translations.json'));current={s['id']:s for f in json.load(open(batch/'files.json')) for s in json.load(open(batch/f"file-{f['id']}-strings.json"))};fileids=[f['id'] for f in json.load(open(batch/'files.json'))]
oldids={121731:1924449,121735:1924563};correction={p['stringId'] for p in props if p['decision']=='quality-correction'};retained={p['stringId'] for p in props if p['decision']=='retain-existing'}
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
submitted=[p for p in props if p['decision']!='retain-existing']
for p in props:
 if req(f"/projects/159/strings/{p['stringId']}")['data']['text']!=current[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 rows=req(f"/projects/159/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 if p['stringId'] in correction:
  if not any(x['id']==oldids[p['stringId']] and x['text']=='Fortsätt' for x in rows):raise SystemExit('expected TM suggestion missing '+str(p['stringId']))
 elif p['stringId'] in retained:
  if not any(x['text']=='Discourse' for x in rows):raise SystemExit('product name suggestion missing')
 elif rows:raise SystemExit('translation appeared since review '+str(p['stringId']))
 time.sleep(.15)
old={}
for fid in fileids:
 rows=req(f"/projects/159/approvals?fileId={fid}&languageId=sv&limit=500").get('data',[]);old[fid]=[x.get('data',x) for x in rows]
save('pre-upload-approvals.json',old)
qa=req('/projects/159/translations/validate-qa-checks','POST',[{'stringId':p['stringId'],'languageId':'sv','text':p['translation']} for p in submitted]);save('crowdin-qa-preflight.json',qa)
print('QA preflight',json.dumps(qa,ensure_ascii=False)[:6500],flush=True)
receipts=[]
for p in submitted:
 if p['stringId'] in correction:
  req(f"/projects/159/translations/{oldids[p['stringId']]}",'DELETE');time.sleep(.4)
 body={'stringId':p['stringId'],'languageId':'sv','text':p['translation']};d=req('/projects/159/translations','POST',body).get('data',{})
 receipts.append({'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':d.get('id'),'kind':p['decision']})
 print('uploaded',p['decision'],p['stringId'],d.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/159/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];matches=[x for x in rows if x.get('text')==p['translation']]
 if not matches:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':matches[-1]['id'],'kind':p['decision']});time.sleep(.2)
save('verified-translations.json',verified)
pr=req('/projects/159/branches/851/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=[]
for fid in fileids:qa+=req(f"/projects/159/qa-checks?languageIds=sv&fileId={fid}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
for fid in fileids:
 now=req(f"/projects/159/approvals?fileId={fid}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in now}!={x['id'] for x in old[fid]}:raise SystemExit('approval state changed '+str(fid))
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'QA',len(qa),'approvals unchanged',flush=True)
