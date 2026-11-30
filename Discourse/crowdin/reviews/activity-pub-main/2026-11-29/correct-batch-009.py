import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/activity-pub-main/2026-11-29');x=json.load(open(B/'batch-009-corrections.json'))[0]
def req(path,method='GET',body=None):
 d=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=d,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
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
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');b=[z.get('data',z) for z in r.get('data',[])];out+=b
  if len(b)<100:return out
  off+=100
live=req(f"/projects/281/strings/{x['stringId']}")['data'];assert live['text']==x['source']
trs=rows(f"/projects/281/translations?languageId=sv&stringId={x['stringId']}");assert any(z.get('text')==x['originalTarget'] for z in trs);assert not any(z.get('text')==x['target'] for z in trs)
old={fid:rows(f'/projects/281/approvals?fileId={fid}&languageId=sv') for fid in (1921,1923)}
p={'stringId':x['stringId'],'languageId':'sv','text':x['target']};qa=req('/projects/281/translations/validate-qa-checks','POST',[p]);(B/'batch-009-correction-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print('QA',json.dumps(qa,ensure_ascii=False),flush=True)
r=req('/projects/281/translations','POST',p);(B/'batch-009-correction-receipt.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print('submitted',r.get('data',{}).get('id'),flush=True)
trs=rows(f"/projects/281/translations?languageId=sv&stringId={x['stringId']}");assert any(z.get('text')==x['target'] for z in trs)
after={fid:rows(f'/projects/281/approvals?fileId={fid}&languageId=sv') for fid in (1921,1923)};assert {fid:{z['id'] for z in old[fid]} for fid in old}=={fid:{z['id'] for z in after[fid]} for fid in old}
(B/'batch-009-correction-verification.json').write_text(json.dumps({'stringId':x['stringId'],'verified':True,'approvalsUnchanged':True,'translationCount':len(trs)},ensure_ascii=False,indent=2)+'\n');print('readback verified; approvals unchanged',flush=True)
