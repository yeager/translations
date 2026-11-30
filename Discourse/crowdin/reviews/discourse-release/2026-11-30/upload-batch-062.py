import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30');ALLOW={(38558,'other'),(38620,'one'),(38620,'other'),(38622,'one'),(38622,'other'),(38624,'one'),(38624,'other'),(38638,'one'),(38638,'other'),(38640,'one'),(38640,'other'),(38642,'one'),(38642,'other'),(38644,'one'),(38644,'other')}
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
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');z=[x.get('data',x) for x in r.get('data',[])];out+=z
  if len(z)<100:return out
  off+=100
def save(n,x):(B/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
seeds=json.load(open(B/'batch-062-seed.json'));props=json.load(open(B/'batch-062-proposed.json'));pending=[];existing=[]
for x in seeds:
 live=req(f"/projects/4/strings/{x['stringId']}")['data']
 if live.get('branchId')!=244 or live['fileId']!=x['fileId'] or live['text']!=x['source']:raise SystemExit('source/branch changed '+str(x['stringId']))
 time.sleep(.1)
fids=sorted({x['fileId'] for x in seeds});old={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-062-pre-upload-approvals.json',old)
for p in props:
 cat=p.get('pluralCategoryName') or 'none';trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 hit=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and t.get('text')==p['text']]
 if hit:existing.append({'stringId':p['stringId'],'pluralCategoryName':cat,'text':p['text'],'translationId':hit[0].get('id'),'verified':True})
 else:
  different=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and not t.get('isPreTranslated')]
  if different and (p['stringId'],cat) not in ALLOW:raise SystemExit('unexpected different human translation '+str(p['stringId'])+'/'+cat)
  pending.append(p)
 time.sleep(.1)
save('batch-062-upload-retained-forms.json',existing)
qa=req('/projects/4/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p} for p in pending]);save('batch-062-upload-qa-preflight.json',qa)
if any(x.get('data',{}).get('category')=='duplicate' for x in qa.get('data',[])):raise SystemExit('duplicate QA blocker')
print('uploading',len(pending),'forms; retaining',len(existing),'exact forms',flush=True)
receipt=[]
for p in pending:
 d=req('/projects/4/translations','POST',{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p}).get('data',{})
 item={'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':d.get('id')};receipt.append(item);save('batch-062-upload-receipts.json',receipt);print('submitted',item['stringId'],item['pluralCategoryName'],item['translationId'],flush=True);time.sleep(2)
verified=list(existing)
for p in pending:
 cat=p.get('pluralCategoryName') or 'none';trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hit=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and t.get('text')==p['text']]
 verified.append({'stringId':p['stringId'],'pluralCategoryName':cat,'text':p['text'],'verified':bool(hit),'translationId':hit[0].get('id') if hit else None})
 if not hit:raise SystemExit('readback failed '+str(p['stringId'])+'/'+cat)
 time.sleep(.1)
save('batch-062-post-upload-verification.json',verified);after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-062-post-upload-approvals.json',after)
if any({x['id'] for x in old[fid]}!={x['id'] for x in after[fid]} for fid in old):raise SystemExit('approval set changed')
print('verified',sum(x.get('verified',True) for x in verified),'/',len(verified),'forms; approvals unchanged',sum(map(len,after.values())),flush=True)
