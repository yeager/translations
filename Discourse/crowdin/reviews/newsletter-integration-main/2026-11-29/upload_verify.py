import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/newsletter-integration-main/2026-11-29');batch=Path('original/batches/newsletter-integration-preupload-current-20261129-142645')
files=json.load(open(batch/'files.json'));source={s['id']:s for f in files for s in json.load(open(batch/f"file-{f['id']}-strings.json"))};props=json.load(open(base/'proposed-translations.json'))
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d): (base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
for p in props:
 live=req(f"/projects/155/strings/{p['stringId']}")['data']
 if live['text']!=source[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 existing=req(f"/projects/155/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 if existing:raise SystemExit('translation appeared '+str(p['stringId']))
 time.sleep(.2)
old={}
for f in files:
 fid=f['id'];a=req(f'/projects/155/approvals?fileId={fid}&languageId=sv&limit=500').get('data',[]);old[fid]=[x.get('data',x) for x in a]
save('pre-upload-approvals.json',old)
qa=req('/projects/155/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text')} for p in props]);save('crowdin-qa-preflight.json',qa)
receipts=[]
for p in props:
 d=req('/projects/155/translations','POST',p).get('data',{});receipts.append({'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text']});print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/155/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];found=[x for x in rows if x.get('text')==p['text']]
 if not found:raise SystemExit('verify failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'translationId':found[-1]['id'],'text':p['text']});time.sleep(.25)
save('verified-translations.json',verified)
pr=req('/projects/155/branches/773/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=[]
for f in files:qa+=req(f"/projects/155/qa-checks?languageIds=sv&fileId={f['id']}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
for f in files:
 now=req(f"/projects/155/approvals?fileId={f['id']}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in old[f['id']]}!={x['id'] for x in now}:raise SystemExit('approvals changed '+str(f['id']))
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'qa failures',len(qa),'approvals unchanged',flush=True)
