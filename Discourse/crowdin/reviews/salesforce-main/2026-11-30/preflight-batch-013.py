import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/salesforce-main/2026-11-30')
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
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[x.get('data',x) for x in r.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
forms=json.load(open(B/'batch-013-proposed.json'))
for p in forms:
 s=req(f"/projects/142/strings/{p['stringId']}")['data']
 if s.get('branchId')!=662 or s.get('fileId')!=p['fileId'] or s.get('text')!=p['source']:raise SystemExit('source/branch/file changed '+str(p['stringId']))
 t=rows(f"/projects/142/translations?languageId=sv&stringId={p['stringId']}")
 existing=[x for x in t if x.get('text') and not x.get('isPreTranslated')]
 if existing:raise SystemExit('human translation appeared '+str(p['stringId']))
 time.sleep(.1)
old={fid:rows(f'/projects/142/approvals?fileId={fid}&languageId=sv') for fid in (664,666)}
(B/'batch-013-pre-upload-approvals.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/142/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p and p[k] is not None} for p in forms])
(B/'batch-013-crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourcesVerified':len(forms),'noExistingHumanTranslations':len(forms),'qa':qa},ensure_ascii=False,indent=2))
