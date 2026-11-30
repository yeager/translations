import json,os,time,urllib.request,urllib.error
from pathlib import Path
T=os.environ['CROWDIN_TOKEN'];A='https://discourse.api.crowdin.com/api/v2';O=Path('reviews/discourse-latest/2026-11-30')
def rows(path):
 out=[];off=0
 while 1:
  q=urllib.request.Request(A+path+f'?limit=100&offset={off}',headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
  for i in range(7):
   try:
    with urllib.request.urlopen(q,timeout=60) as r:d=json.load(r);break
   except urllib.error.HTTPError as e:
    if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
    raise
  page=[x.get('data',x) for x in d.get('data',[])];out+=page
  if len(page)<100:return out
  off+=100
for bid,name in [(785,'latest'),(244,'release')]:
 r=rows(f'/projects/4/branches/{bid}/languages/progress');sv=[x for x in r if x.get('languageId')=='sv'];(O/f'progress-{name}-final.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n');print(name,json.dumps(sv,ensure_ascii=False))
