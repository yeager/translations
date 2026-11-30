import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-29')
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
items=json.load(open(B/'batch-005-seed.json'));props=json.load(open(B/'batch-005-proposed.json'));proposed={p['stringId']:[] for p in props}
for p in props:proposed[p['stringId']].append(p)
for x in items:
 live=req(f"/projects/4/strings/{x['stringId']}")['data']
 if live.get('branchId')!=244 or live['fileId']!=x['fileId'] or live['text']!=x['source']:raise SystemExit('source/branch changed '+str(x['stringId']))
 time.sleep(.1)
fids=sorted({x['fileId'] for x in items});old={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-005-pre-upload-approvals.json',old)
existing={};pending=[]
for p in props:
 cat=p.get('pluralCategoryName') or 'none';trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 hit=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and t.get('text')==p['text']]
 if hit:
  existing[p['stringId'],cat]={'stringId':p['stringId'],'pluralCategoryName':cat,'text':p['text'],'translationId':hit[0].get('id'),'provider':hit[0].get('provider'),'isPreTranslated':hit[0].get('isPreTranslated'),'verified':True}
 else:
  unexpected=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and not t.get('isPreTranslated')]
  if unexpected:raise SystemExit('different human translation needs review '+str(p['stringId'])+'/'+cat)
  pending.append(p)
 time.sleep(.1)
save('batch-005-existing-form-verification.json',list(existing.values()))
qa=req('/projects/4/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p} for p in pending]) if pending else {};save('batch-005-resume-crowdin-qa-preflight.json',qa);print('pending forms',len(pending),'already exact',len(existing),'QA',json.dumps(qa,ensure_ascii=False)[:3000],flush=True)
receipt=[]
for p in pending:
 d=req('/projects/4/translations','POST',{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p}).get('data',{})
 item={'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':d.get('id')};receipt.append(item);save('batch-005-resume-upload-receipts.json',receipt);print('submitted',item['stringId'],item['pluralCategoryName'],item['translationId'],flush=True);time.sleep(2)
verified=list(existing.values())
for p in pending:
 cat=p.get('pluralCategoryName') or 'none';trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hit=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and t.get('text')==p['text']]
 verified.append({'stringId':p['stringId'],'pluralCategoryName':cat,'text':p['text'],'verified':bool(hit),'translationId':hit[0].get('id') if hit else None})
 if not hit:raise SystemExit('readback failed '+str(p['stringId'])+'/'+cat)
 time.sleep(.1)
save('batch-005-post-upload-verification.json',verified);after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-005-post-upload-approvals.json',after)
if any({x['id'] for x in old[fid]}!={x['id'] for x in after[fid]} for fid in old):raise SystemExit('approval set changed')
print('verified',sum(x.get('verified',True) for x in verified),'/',len(verified),'forms; approvals unchanged',sum(map(len,after.values())),flush=True)
