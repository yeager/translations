import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/gifs-main/2026-11-29')
props=json.load(open(base/'link-corrections.json'));all_props=json.load(open(base/'proposed-translations.json'));receipts=json.load(open(base/'upload-receipts.json'));oldids={x['stringId']:x['translationId'] for x in receipts};sources={x['stringId']:x['source'] for x in all_props}
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d): (base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Re-fetch each source and confirm only the expected unapproved suggestion will be replaced.
for p in props:
 if req(f"/projects/200/strings/{p['stringId']}")['data']['text']!=sources[p['stringId']]:raise SystemExit('source changed '+str(p['stringId']))
 rows=req(f"/projects/200/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 if not any(x['id']==oldids[p['stringId']] for x in rows):raise SystemExit('old suggestion changed '+str(p['stringId']))
 time.sleep(.2)
oldapprovals=req('/projects/200/approvals?fileId=1048&languageId=sv&limit=500').get('data',[]);oldapprovals=[x.get('data',x) for x in oldapprovals]
qa=req('/projects/200/translations/validate-qa-checks','POST',[{'stringId':p['stringId'],'languageId':'sv','text':p['translation']} for p in props]);save('link-corrections-qa.json',qa)
print('correction QA preflight:',json.dumps(qa,ensure_ascii=False)[:3000],flush=True)
receipts=[]
for p in props:
 req(f"/projects/200/translations/{oldids[p['stringId']]}",'DELETE');time.sleep(.4)
 body={'stringId':p['stringId'],'languageId':'sv','text':p['translation']};row=req('/projects/200/translations','POST',body).get('data',{})
 receipts.append({'stringId':p['stringId'],'deletedTranslationId':oldids[p['stringId']],'translationId':row.get('id'),'text':p['translation']})
 print('replaced',p['stringId'],row.get('id'),flush=True);time.sleep(2)
save('link-correction-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/200/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];matches=[x for x in rows if x.get('text')==p['translation']]
 if not matches:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'translationId':matches[-1]['id'],'text':p['translation']});time.sleep(.2)
save('link-corrections-verified.json',verified)
pr=req('/projects/200/branches/1046/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-corrections-progress.json',pr)
qa=req('/projects/200/qa-checks?languageIds=sv&fileId=1048&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];save('post-corrections-qa.json',qa)
now=req('/projects/200/approvals?fileId=1048&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now]
if {x['id'] for x in now}!={x['id'] for x in oldapprovals}:raise SystemExit('approval state changed')
print('verified corrections',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'qa',len(qa),'approvals unchanged',flush=True)
