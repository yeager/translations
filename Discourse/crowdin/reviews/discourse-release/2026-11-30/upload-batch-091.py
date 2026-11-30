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
forms=json.load(open(B/'batch-091-proposed.json'));receipts=[]
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data'];ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if s.get('branchId')!=244 or s.get('fileId')!=p['fileId'] or s.get('text')!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 vals=p['text'] if isinstance(p['text'],dict) else {'none':p['text']}
 for cat,text in vals.items():
  found=[x for x in ts if x.get('text')==text and (x.get('pluralCategoryName') or 'none')==cat]
  if len(found)>1:raise SystemExit('duplicate already present '+str(p['stringId'])+' '+cat)
  if found:
   receipts.append({'stringId':p['stringId'],'translationId':found[0]['id'],'pluralCategoryName':None if cat=='none' else cat,'text':text,'alreadyPresent':True});continue
  if ts and not isinstance(p['text'],dict):raise SystemExit('unexpected translation appeared '+str(p['stringId']))
  payload={'stringId':p['stringId'],'languageId':'sv','text':text}
  if cat!='none':payload['pluralCategoryName']=cat
  d=req('/projects/4/translations','POST',payload).get('data',{})
  receipts.append({'stringId':p['stringId'],'translationId':d.get('id'),'pluralCategoryName':None if cat=='none' else cat,'text':text,'alreadyPresent':False});(B/'batch-091-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('submitted',p['stringId'],cat,d.get('id'),flush=True);time.sleep(.35)
(B/'batch-091-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in forms:
 ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");vals=p['text'] if isinstance(p['text'],dict) else {'none':p['text']}
 for cat,text in vals.items():
  hits=[x for x in ts if x.get('text')==text and (x.get('pluralCategoryName') or 'none')==cat]
  if len(hits)!=1:raise SystemExit('readback mismatch '+str(p['stringId'])+' '+cat)
  verified.append({'stringId':p['stringId'],'pluralCategoryName':None if cat=='none' else cat,'translationId':hits[0]['id'],'text':hits[0]['text'],'verified':True})
 time.sleep(.12)
(B/'batch-091-post-upload-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
old=json.load(open(B/'batch-091-pre-upload-approvals.json'));after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in old};(B/'batch-091-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
for fid in old:
 if {x['id'] for x in old[fid]}!={x['id'] for x in after[fid]}:raise SystemExit('approval set changed '+fid)
print(json.dumps({'verifiedStrings':len(forms),'verifiedForms':len(verified),'approvalsUnchanged':{fid:len(v) for fid,v in after.items()}},ensure_ascii=False),flush=True)
