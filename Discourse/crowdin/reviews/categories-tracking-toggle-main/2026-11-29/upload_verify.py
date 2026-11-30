import json,os,time,urllib.request,urllib.error
from pathlib import Path
base=Path('reviews/categories-tracking-toggle-main/2026-11-29');API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise
props=json.load(open(base/'proposed-translations.json'));rec=[]
for p in props:
 result=req('/projects/176/translations','POST',p);d=result.get('data',result);rec.append({'stringId':p['stringId'],'text':p['text'],'translationId':d.get('id')});print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
(base/'upload-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in props:
 rows=req(f"/projects/176/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];match=[x for x in rows if x.get('text')==p['text']]
 if not match:raise SystemExit(f"verify failed {p['stringId']}")
 verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':match[0]['id']});time.sleep(.7)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
progress=req('/projects/176/branches/1000/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/176/qa-checks?languageIds=sv&fileId=1002&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
old=json.load(open('original/batches/categories-tracking-toggle-preupload-current-20261129-124219/file-1002-approvals.json'));now=req('/projects/176/approvals?fileId=1002&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now]
if {x['id'] for x in old}!={x['id'] for x in now}:raise SystemExit('approval list changed')
print('verified',len(verified),'progress',json.dumps(progress,ensure_ascii=False),'qa',json.dumps(qa,ensure_ascii=False),'approvals unchanged')
