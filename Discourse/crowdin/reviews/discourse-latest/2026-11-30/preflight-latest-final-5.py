import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');forms=json.load(open(B/'latest-final-5-proposed.json'))
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=60) as r:raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry '+path)
def rows(path):
 out=[];off=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');p=[x.get('data',x) for x in d.get('data',[])];out+=p
  if len(p)<100:return out
  off+=100
for x in forms:
 s=req(f"/projects/4/strings/{x['stringId']}")['data'];t=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if s.get('branchId')!=785 or s.get('fileId')!=x['fileId'] or s.get('text')!=x['source']:raise SystemExit('source mismatch '+str(x['stringId']))
 if t:raise SystemExit('translation appeared before preflight '+str(x['stringId']))
 time.sleep(.1)
files={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in {x['fileId'] for x in forms}};(B/'latest-final-5-pre-upload-approvals.json').write_text(json.dumps(files,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/4/translations/validate-qa-checks','POST',[{'stringId':x['stringId'],'languageId':'sv','text':x['text']} for x in forms]);(B/'latest-final-5-crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'freshUntranslatedSources':len(forms),'approvalCounts':{k:len(v) for k,v in files.items()},'qa':qa},ensure_ascii=False))
