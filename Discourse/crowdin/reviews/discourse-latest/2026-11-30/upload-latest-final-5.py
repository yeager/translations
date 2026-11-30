import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');forms=json.load(open(B/'latest-final-5-proposed.json'));before=json.load(open(B/'latest-final-5-pre-upload-approvals.json'));receipts=[]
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
 out=[];off=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');p=[x.get('data',x) for x in d.get('data',[])];out+=p
  if len(p)<100:return out
  off+=100
for x in forms:
 s=req(f"/projects/4/strings/{x['stringId']}")['data'];trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if s.get('branchId')!=785 or s.get('text')!=x['source']:raise SystemExit('source changed '+str(x['stringId']))
 if trs:raise SystemExit('translation appeared '+str(x['stringId']))
 d=req('/projects/4/translations','POST',{'stringId':x['stringId'],'languageId':'sv','text':x['text']}).get('data',{});receipts.append({'stringId':x['stringId'],'translationId':d.get('id'),'text':x['text']});(B/'latest-final-5-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('submitted',x['stringId'],d.get('id'),flush=True);time.sleep(2)
verified=[]
for x in forms:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}");hit=[t for t in trs if t.get('text')==x['text']]
 if len(hit)!=1:raise SystemExit('readback failure '+str(x['stringId']))
 verified.append({'stringId':x['stringId'],'translationId':hit[0]['id'],'text':hit[0]['text'],'verified':True});time.sleep(.1)
(B/'latest-final-5-readback.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n');after={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in before};(B/'latest-final-5-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
if any({x['id'] for x in before[fid]}!={x['id'] for x in after[fid]} for fid in before):raise SystemExit('approval set changed')
print('verified',len(verified),'translations; approvals unchanged',sum(map(len,after.values())),flush=True)
