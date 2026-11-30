import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');fix=[x for x in json.load(open(B/'latest-remaining-61-row-review.json'))['entries'] if x['decision']=='revise'];before=json.load(open(B/'corrections-61-pre-upload-approvals.json'));receipts=[]
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=60) as r:raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry '+path)
def rows(path):
 out=[];o=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={o}');z=[x.get('data',x) for x in d.get('data',[])];out+=z
  if len(z)<100:return out
  o+=100
for x in fix:
 src=req(f"/projects/4/strings/{x['stringId']}")['data'];trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if src.get('branchId')!=785 or src.get('text')!=x['source']:raise SystemExit('source changed '+str(x['stringId']))
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}");exact=[t for t in trs if t.get('text')==x['reviewedText']]
 if len(exact)>1:raise SystemExit('duplicate correction proposal '+str(x['stringId']))
 if exact:d=exact[0];label='already submitted'
 else:d=req('/projects/4/translations','POST',{'stringId':x['stringId'],'languageId':'sv','text':x['reviewedText']}).get('data',{});label='submitted';time.sleep(2)
 receipts.append({'stringId':x['stringId'],'translationId':d.get('id'),'text':x['reviewedText'],'reviewedAlternativeTo':[t['id'] for t in x['existingTranslations']]});(B/'corrections-61-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print(label+' reviewed correction',x['stringId'],d.get('id'),flush=True)
verified=[]
for x in fix:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}");hits=[t for t in trs if t.get('text')==x['reviewedText']]
 if len(hits)!=1:raise SystemExit('readback failure '+str(x['stringId']))
 verified.append({'stringId':x['stringId'],'translationId':hits[0]['id'],'text':hits[0]['text'],'verified':True});time.sleep(.15)
(B/'corrections-61-readback.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n');after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in before};(B/'corrections-61-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
if any({x['id'] for x in before[fid]}!={x['id'] for x in after[fid]} for fid in before):raise SystemExit('approval changed')
print('verified',len(verified),'reviewed alternatives; approvals unchanged',sum(map(len,after.values())),flush=True)
