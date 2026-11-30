import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2'; token=os.environ['CROWDIN_TOKEN']; base=Path('reviews/code-review-main/2026-11-29')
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
props=json.load(open(base/'proposed-translations.json')); receipts=[]
for p in props:
 body={k:p[k] for k in ('stringId','languageId','text','addToTm') if k in p}
 if p.get('pluralCategoryName'):body['pluralCategoryName']=p['pluralCategoryName']
 result=req('/projects/87/translations','POST',body); d=result.get('data',result); receipts.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'response':d})
 print('uploaded',p['stringId'],p.get('pluralCategoryName',''),d.get('id'))
 time.sleep(2)
(base/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in props:
 rows=req(f"/projects/87/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 rows=[x.get('data',x) for x in rows]
 ok=[x for x in rows if x.get('text')==p['text'] and (not p.get('pluralCategoryName') or x.get('pluralCategoryName')==p['pluralCategoryName'])]
 if not ok:raise SystemExit(f"VERIFY FAILED {p['stringId']} {p.get('pluralCategoryName')}")
 verified.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':ok[0]['id']})
 time.sleep(1)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
print('verified',len(verified))
# Fresh progress and QA status plus unchanged approvals evidence.
progress=req('/projects/87/branches/519/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress]; sv=[x for x in progress if x.get('languageId')=='sv']
(base/'post-upload-progress.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
qa=[]
for fid in (521,523):
 q=req(f'/projects/87/qa-checks?languageIds=sv&fileId={fid}&limit=500').get('data',[]);qa.extend(x.get('data',x) for x in q)
(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
# Compare approval IDs before/after for review rows.
for fid in (521,523):
 old=json.load(open(f'original/batches/code-review-current-20261129-115927/file-{fid}-approvals.json'))
 new=req(f'/projects/87/approvals?fileId={fid}&languageId=sv&limit=500').get('data',[]);new=[x.get('data',x) for x in new]
 if {x['id'] for x in old}!={x['id'] for x in new}:raise SystemExit(f'approval list changed file {fid}')
print('progress',json.dumps(sv,ensure_ascii=False));print('qa_rows',len(qa),'approvals unchanged')
