import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[x.get('data',x) for x in r.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
forms=json.load(open(B/'batch-009-proposed.json'));old=json.load(open(B/'batch-009-pre-upload-approvals.json'));pending=[];retained=[]
correction_ids={279278,279286,279334,279336}
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data']
 if s.get('branchId')!=785 or s.get('fileId')!=2644 or s.get('text')!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 tr=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if any(x.get('text') and not x.get('isPreTranslated') for x in tr):raise SystemExit('new human translation requires review '+str(p['stringId']))
 hit=[x for x in tr if x.get('text')==p['text']]
 if hit:retained.append({'stringId':p['stringId'],'text':p['text'],'translationId':hit[0]['id'],'verified':True})
 else:
  if any(x.get('text') and not x.get('isPreTranslated') for x in tr):raise SystemExit('unexpected human target '+str(p['stringId']))
  pending.append(p)
 time.sleep(.12)
(B/'batch-009-upload-retained-forms.json').write_text(json.dumps(retained,ensure_ascii=False,indent=2)+'\n')
print('uploading',len(pending),'forms; retaining',len(retained),'exact forms',flush=True)
receipts=[]
for p in pending:
 body={k:p[k] for k in ('stringId','languageId','text','pluralCategoryName') if k in p and p[k] is not None}
 d=req('/projects/4/translations','POST',body).get('data',{})
 item={'stringId':p['stringId'],'text':p['text'],'translationId':d.get('id'),'correctionOfPretranslation':p['stringId'] in correction_ids};receipts.append(item)
 (B/'batch-009-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
 print('submitted',item['stringId'],item['translationId'],flush=True);time.sleep(1.5)
verified=list(retained)
for p in pending:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hit=[x for x in trs if x.get('text')==p['text']]
 item={'stringId':p['stringId'],'text':p['text'],'translationId':hit[0]['id'] if hit else None,'verified':bool(hit)};verified.append(item)
 if not hit:raise SystemExit('readback failed '+str(p['stringId']))
 time.sleep(.12)
(B/'batch-009-post-upload-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in ('2644',)}
(B/'batch-009-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
if any({x['id'] for x in old[fid]}!={x['id'] for x in after[fid]} for fid in old):raise SystemExit('approval set changed')
print('verified',sum(x['verified'] for x in verified),'/',len(verified),'forms; approvals unchanged',sum(map(len,after.values())),flush=True)
