import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=60) as r:raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');z=[x.get('data',x) for x in d.get('data',[])];out+=z
  if len(z)<100:return out
  off+=100
forms=json.load(open(B/'batch-089-proposed.json'))
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data'];ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if s.get('branchId')!=244 or s.get('fileId')!=p['fileId'] or s.get('text')!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 if ts:raise SystemExit('translation appeared '+str(p['stringId']))
 time.sleep(.1)
ids=sorted({p['fileId'] for p in forms});approvals={str(fid):rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in ids};(B/'batch-089-pre-upload-approvals.json').write_text(json.dumps(approvals,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/4/translations/validate-qa-checks','POST',[{**{'stringId':p['stringId'],'languageId':'sv','text':txt}, **({'pluralCategoryName':cat} if cat else {})} for p in forms for cat,txt in ((p['text'].items()) if isinstance(p['text'],dict) else [(None,p['text'])])]);(B/'batch-089-crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(forms),'approvalCounts':{k:len(v) for k,v in approvals.items()},'qa':qa},ensure_ascii=False))
