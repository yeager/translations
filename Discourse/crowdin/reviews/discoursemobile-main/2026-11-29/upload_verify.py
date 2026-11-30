import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discoursemobile-main/2026-11-29')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode()
 q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    b=r.read();return json.loads(b) if b else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  res=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[x.get('data',x) for x in res.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
def save(name,obj):(B/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
review={x['stringId']:x for x in json.load(open(B/'review-decisions.json'))};props=json.load(open(B/'proposed-translations.json'))
# Confirm all source strings and expected current state against latest API before this batch.
for sid,x in review.items():
 live=req(f'/projects/68/strings/{sid}')['data']
 if live['text']!=x['source']:raise SystemExit('source changed '+str(sid))
 current=rows(f'/projects/68/translations?languageId=sv&stringId={sid}')
 if x['decision']=='new' and current:raise SystemExit('translation appeared '+str(sid))
 if x['decision']=='correction' and not current:raise SystemExit('approved translation disappeared '+str(sid))
 time.sleep(.12)
old=rows('/projects/68/approvals?fileId=470&languageId=sv');save('pre-upload-approvals.json',old)
body=[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p} for p in props]
qa=req('/projects/68/translations/validate-qa-checks','POST',body);save('crowdin-qa-preflight.json',qa)
print('preflight:',json.dumps(qa,ensure_ascii=False)[:4500],flush=True)
receipts=[]
for p in props:
 res=req('/projects/68/translations','POST',{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p}).get('data',{})
 rec={'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':res.get('id')};receipts.append(rec);save('upload-receipts.json',receipts)
 print('submitted',p['stringId'],p.get('pluralCategoryName'),res.get('id'),flush=True);time.sleep(2)
verified=[]
for p in props:
 actual=rows(f"/projects/68/translations?languageId=sv&stringId={p['stringId']}")
 hits=[x for x in actual if x.get('text')==p['text'] and x.get('pluralCategoryName')==p.get('pluralCategoryName')]
 verified.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'verified':bool(hits),'translationId':hits[0].get('id') if hits else None})
 if not hits:raise SystemExit('readback failed '+str(p['stringId']))
 time.sleep(.12)
save('post-upload-verification.json',verified)
progress=rows('/projects/68/branches/468/languages/progress');save('post-upload-progress.json',[x for x in progress if x.get('languageId')=='sv'])
qa_after=rows('/projects/68/qa-checks?languageIds=sv&fileId=470');save('post-upload-qa.json',qa_after)
now=rows('/projects/68/approvals?fileId=470&languageId=sv');save('post-upload-approvals.json',now)
if {x['id'] for x in old}!={x['id'] for x in now}:raise SystemExit('approval set changed')
print('verified',sum(x['verified'] for x in verified),'/',len(verified),'QA rows',len(qa_after),'approvals preserved',len(now),flush=True)
