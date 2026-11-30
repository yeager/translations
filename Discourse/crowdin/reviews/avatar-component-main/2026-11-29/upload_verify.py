import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2'; token=os.environ['CROWDIN_TOKEN']; base=Path('reviews/avatar-component-main/2026-11-29')
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for attempt in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:
    time.sleep(max(2**attempt,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retries exhausted '+path)
props=json.load(open(base/'proposed-translations.json'))
# Capture existing approvals immediately before mutation.
old=req('/projects/267/approvals?fileId=1183&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old]
(base/'pre-upload-approvals.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
receipts=[]
for p in props:
 body={k:p[k] for k in ('stringId','languageId','text','addToTm') if k in p}
 result=req('/projects/267/translations','POST',body); d=result.get('data',result)
 receipts.append({'stringId':p['stringId'],'text':p['text'],'translationId':d.get('id'),'response':d})
 print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
(base/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in props:
 rows=req(f"/projects/267/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];ok=[x for x in rows if x.get('text')==p['text']]
 if not ok:raise SystemExit(f"VERIFY FAILED {p['stringId']}")
 verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':ok[0]['id']});time.sleep(1)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
progress=req('/projects/267/branches/1181/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/267/qa-checks?languageIds=sv&fileId=1183&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
now=req('/projects/267/approvals?fileId=1183&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now];assert {x['id'] for x in old}=={x['id'] for x in now},'approval list changed'
print('verified',len(verified),'progress',json.dumps(progress,ensure_ascii=False),'qa flags',len(qa),'approvals unchanged')
