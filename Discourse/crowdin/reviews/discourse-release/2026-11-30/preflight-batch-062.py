import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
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
seeds=json.load(open(B/'batch-062-seed.json'));props=json.load(open(B/'batch-062-proposed.json'));pby={}
for p in props:pby.setdefault(p['stringId'],[]).append(p)
for x in seeds:
 live=req(f"/projects/4/strings/{x['stringId']}")['data']
 if live.get('branchId')!=244 or live['fileId']!=x['fileId'] or live['text']!=x['source']:raise SystemExit('source/branch changed '+str(x['stringId']))
 time.sleep(.1)
fids=sorted({x['fileId'] for x in seeds});old={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};save('batch-062-pre-upload-approvals.json',old)
pending=[];existing=[];review_corrections=[]
allowed={(38558,'other'),(38620,'one'),(38620,'other'),(38622,'one'),(38622,'other'),(38624,'one'),(38624,'other'),(38638,'one'),(38638,'other'),(38640,'one'),(38640,'other'),(38642,'one'),(38642,'other'),(38644,'one'),(38644,'other')}
for p in props:
 cat=p.get('pluralCategoryName') or 'none';trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 hit=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and t.get('text')==p['text']]
 if hit:existing.append({'stringId':p['stringId'],'pluralCategoryName':cat,'text':p['text'],'translationId':hit[0].get('id'),'provider':hit[0].get('provider'),'isPreTranslated':hit[0].get('isPreTranslated'),'verified':True})
 else:
  different=[t for t in trs if (t.get('pluralCategoryName') or 'none')==cat and not t.get('isPreTranslated')]
  if different and (p['stringId'],cat) not in allowed:raise SystemExit('human translation appeared or needs review '+str(p['stringId'])+'/'+cat)
  if different:review_corrections.append({'stringId':p['stringId'],'pluralCategoryName':cat,'previous':[t.get('text') for t in different],'proposed':p['text']})
  pending.append(p)
 time.sleep(.1)
save('batch-062-existing-form-verification.json',existing);save('batch-062-existing-translation-corrections.json',review_corrections)
qa=req('/projects/4/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p} for p in pending]);save('batch-062-crowdin-qa-preflight.json',qa)
print(json.dumps({'pending':len(pending),'exactExisting':len(existing),'corrections':review_corrections,'qa':qa},ensure_ascii=False,indent=2))
