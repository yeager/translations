import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/doc-categories-main/2026-11-29');items=json.load(open(B/'existing-suggestions-corrections.json'))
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
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');b=[z.get('data',z) for z in r.get('data',[])];out+=b
  if len(b)<100:return out
  off+=100
for x in items:
 live=req(f"/projects/289/strings/{x['stringId']}")['data'];assert live['text']==x['source'],x['stringId']
 trs=rows(f"/projects/289/translations?languageId=sv&stringId={x['stringId']}")
 olds=x['old'].values() if isinstance(x['old'],dict) else [x['old']]
 for old in olds:assert any(t.get('text')==old for t in trs),(x['stringId'],old)
 time.sleep(.1)
old={fid:rows(f'/projects/289/approvals?fileId={fid}&languageId=sv') for fid in (2551,2553)}
props=[]
for x in items:
 if isinstance(x['target'],dict):
  for cat,t in x['target'].items():props.append({'stringId':x['stringId'],'languageId':'sv','text':t,'pluralCategoryName':cat})
 else:props.append({'stringId':x['stringId'],'languageId':'sv','text':x['target']})
qa=req('/projects/289/translations/validate-qa-checks','POST',props);(B/'existing-corrections-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print('QA',json.dumps(qa,ensure_ascii=False),flush=True)
receipts=[]
for p in props:
 d=req('/projects/289/translations','POST',p).get('data',{});receipts.append({'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':d.get('id')});print('submitted',p['stringId'],p.get('pluralCategoryName',''),d.get('id'),flush=True);time.sleep(2)
(B/'existing-corrections-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
for p in props:
 trs=rows(f"/projects/289/translations?languageId=sv&stringId={p['stringId']}");assert any(t.get('text')==p['text'] and ('pluralCategoryName' not in p or t.get('pluralCategoryName')==p['pluralCategoryName']) for t in trs),(p['stringId'],p.get('pluralCategoryName'))
after={fid:rows(f'/projects/289/approvals?fileId={fid}&languageId=sv') for fid in (2551,2553)};assert {fid:{z['id'] for z in old[fid]} for fid in old}=={fid:{z['id'] for z in after[fid]} for fid in old}
(B/'existing-corrections-verification.json').write_text(json.dumps({'verifiedForms':len(props),'approvalsUnchanged':True},ensure_ascii=False,indent=2)+'\n');print('verified',len(props),'forms; approvals unchanged',flush=True)
