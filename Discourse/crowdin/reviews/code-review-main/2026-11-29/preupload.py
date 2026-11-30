import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2'; token=os.environ['CROWDIN_TOKEN']
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for attempt in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:
    time.sleep(max(2**attempt,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retries exhausted '+path)
props=json.load(open('reviews/code-review-main/2026-11-29/proposed-translations.json'))
pre=[]
for p in props:
 r={k:p[k] for k in ('stringId','languageId','text')}
 if p.get('pluralCategoryName'):r['pluralCategoryName']=p['pluralCategoryName']
 pre.append(r)
res=req('/projects/87/translations/validate-qa-checks','POST',pre)
Path('reviews/code-review-main/2026-11-29/crowdin-qa-preflight.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(res,ensure_ascii=False,indent=2)[:12000])
