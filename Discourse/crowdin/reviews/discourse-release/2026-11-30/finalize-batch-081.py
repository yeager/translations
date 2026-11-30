import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path):
 for i in range(7):
  q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry limit '+path)
def rows(path):
 a=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');z=[x.get('data',x) for x in d.get('data',[])];a+=z
  if len(z)<100:return a
  off+=100
progress=[x for x in rows('/projects/4/branches/244/languages/progress') if x.get('languageId')=='sv'];(B/'batch-081-progress-after-upload.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
qa={str(fid):rows(f'/projects/4/qa-checks?languageIds=sv&fileId={fid}') for fid in [248,2640]};(B/'batch-081-post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'progress':progress,'qaCounts':{k:len(v) for k,v in qa.items()}},ensure_ascii=False))
