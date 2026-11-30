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
forms=json.load(open(B/'batch-081-proposed.json'));cor=json.load(open(B/'batch-081-corrections.json'));rec=[]
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data'];ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if s.get('branchId')!=244 or s.get('fileId')!=p['fileId'] or s.get('text')!=p['source']:raise SystemExit('new source changed '+str(p['stringId']))
 if ts:raise SystemExit('new translation appeared '+str(p['stringId']))
 d=req('/projects/4/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['text']}).get('data',{})
 rec.append({'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'kind':'new'});(B/'batch-081-upload-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');print('submitted new',p['stringId'],d.get('id'),flush=True);time.sleep(.4)
for p in cor:
 s=req(f"/projects/4/strings/{p['stringId']}")['data'];ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if s.get('branchId')!=244 or s.get('fileId')!=p['fileId'] or s.get('text')!=p['source']:raise SystemExit('correction source changed '+str(p['stringId']))
 if not any(t.get('id')==p['existingTranslationId'] and t.get('text')==p['existingText'] for t in ts):raise SystemExit('original TM changed '+str(p['stringId']))
 if any(t.get('text')==p['text'] for t in ts):raise SystemExit('correction already present '+str(p['stringId']))
 d=req('/projects/4/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['text']}).get('data',{})
 rec.append({'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'kind':'correction','keptTranslationId':p['existingTranslationId']});(B/'batch-081-upload-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');print('submitted correction',p['stringId'],d.get('id'),flush=True);time.sleep(.4)
verified=[]
for p in forms+cor:
 source=(forms if p in forms else cor)
 if p in forms:
  ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");found=[x for x in ts if x.get('text')==p['text']]
  if len(found)!=1:raise SystemExit('new readback mismatch '+str(p['stringId']))
  verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':found[0]['id'],'verified':True,'kind':'new'})
 else:
  ts=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");found=[x for x in ts if x.get('text')==p['text']];old=[x for x in ts if x.get('id')==p['existingTranslationId'] and x.get('text')==p['existingText']]
  if len(found)!=1 or len(old)!=1:raise SystemExit('correction readback mismatch '+str(p['stringId']))
  verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':found[0]['id'],'originalTmStillPresent':True,'verified':True,'kind':'correction'})
 time.sleep(.12)
(B/'batch-081-post-upload-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
old=json.load(open(B/'batch-081-pre-upload-approvals.json'));after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in old};(B/'batch-081-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
for fid in old:
 if {x['id'] for x in old[fid]}!={x['id'] for x in after[fid]}:raise SystemExit('approval set changed in '+fid)
print(json.dumps({'verifiedNew':len(forms),'verifiedCorrections':len(cor),'approvalsUnchanged':{fid:len(v) for fid,v in after.items()}},ensure_ascii=False),flush=True)
