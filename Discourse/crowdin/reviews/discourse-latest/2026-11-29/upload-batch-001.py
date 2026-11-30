import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-29')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[x.get('data',x) for x in r.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
def save(n,x):(B/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
items=json.load(open(B/'batch-001-decisions.json'));props=json.load(open(B/'batch-001-proposed.json'));already=set()
for x in items:
 live=req(f"/projects/4/strings/{x['stringId']}")['data']
 if live['text']!=x['source']:raise SystemExit('source changed '+str(x['stringId']))
 tr=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if x['decision']=='new' and tr:
  if any(t.get('text')==x['target'] for t in tr):already.add(x['stringId'])
  else:raise SystemExit('new translation appeared '+str(x['stringId']))
 time.sleep(.1)
fids=sorted({x['fileId'] for x in items});old={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-001-pre-upload-approvals.json',old)
qa_body=[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p} for p in props]
qa=req('/projects/4/translations/validate-qa-checks','POST',qa_body);save('batch-001-crowdin-qa-preflight.json',qa);print('QA preflight:',json.dumps(qa,ensure_ascii=False)[:4000],flush=True)
receipt=[]
for p in props:
 if p['stringId'] in already:
  trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hit=next(t for t in trs if t.get('text')==p['text']);receipt.append({'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':hit.get('id'),'alreadySubmitted':True});save('batch-001-upload-receipts.json',receipt);print('already submitted',p['stringId'],hit.get('id'),flush=True);continue
 d=req('/projects/4/translations','POST',{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p}).get('data',{})
 receipt.append({'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':d.get('id')});save('batch-001-upload-receipts.json',receipt)
 print('submitted',p['stringId'],d.get('id'),flush=True);time.sleep(2)
verified=[]
for p in props:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hit=[t for t in trs if t.get('text')==p['text'] and ('pluralCategoryName' not in p or t.get('pluralCategoryName')==p['pluralCategoryName'])]
 verified.append({'stringId':p['stringId'],'text':p['text'],'verified':bool(hit),'translationId':hit[0].get('id') if hit else None})
 if not hit:raise SystemExit('readback failed '+str(p['stringId']))
 time.sleep(.12)
save('batch-001-post-upload-verification.json',verified)
after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-001-post-upload-approvals.json',after)
if any({x['id'] for x in old[fid]}!={x['id'] for x in after[fid]} for fid in old):raise SystemExit('approval set changed')
print('verified',sum(x['verified'] for x in verified),'/',len(verified),'approvals unchanged',sum(map(len,after.values())),flush=True)
