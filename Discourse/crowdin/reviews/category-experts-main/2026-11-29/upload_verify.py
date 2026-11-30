import json,os,time,urllib.request,urllib.error
from pathlib import Path
base=Path('reviews/category-experts-main/2026-11-29');API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:800])
 raise RuntimeError('retries exhausted '+path)
props=json.load(open(base/'proposed-translations.json'));rec=[]
for p in props:
 r=req('/projects/93/translations','POST',p);d=r.get('data',r);rec.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':d.get('id')});print('uploaded',p['stringId'],p.get('pluralCategoryName',''),d.get('id'),flush=True);time.sleep(1.5)
(base/'upload-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in props:
 rows=req(f"/projects/93/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 found=[x for x in rows if x.get('text')==p['text'] and (not p.get('pluralCategoryName') or x.get('pluralCategoryName')==p['pluralCategoryName'])]
 if not found:raise SystemExit(f"VERIFY FAILED {p['stringId']} {p.get('pluralCategoryName')}")
 verified.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':found[0]['id']});time.sleep(.5)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
progress=req('/projects/93/branches/535/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
qa=[]
for fid in (537,539):
 data=req(f'/projects/93/qa-checks?languageIds=sv&fileId={fid}&limit=500').get('data',[]);qa.extend(x.get('data',x) for x in data)
(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
# Confirm no approvals were added/removed.
for fid in (537,539):
 old=json.load(open(f'original/batches/category-experts-current-20261129-123135/file-{fid}-approvals.json'));oldids={x['id'] for x in old}
 now=req(f'/projects/93/approvals?fileId={fid}&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in now}!=oldids:raise SystemExit(f'approval list changed for file {fid}')
print('verified',len(verified),'progress',json.dumps(progress,ensure_ascii=False),'qa flags',json.dumps(qa,ensure_ascii=False),'approvals unchanged')
