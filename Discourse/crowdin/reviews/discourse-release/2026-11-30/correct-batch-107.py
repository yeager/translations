import json,os,time,urllib.error,urllib.request
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path(__file__).parent;props=json.load(open(B/'batch-107-revisions.json'))
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=60) as r:
    raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(min(int(e.headers.get('Retry-After','2')),90),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
for p in props:
 s=req(f"/projects/4/strings/{p['stringId']}")['data']
 if (s.get('branchId'),s.get('fileId'),s.get('text'))!=(244,p['fileId'],p['source']):raise SystemExit('source changed')
 d=req('/projects/4/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['text']})['data']
 if d.get('text')!=p['text']:raise SystemExit('bad response')
 time.sleep(.4)
rows=req('/projects/4/translations?languageId=sv&stringId=215775').get('data',[]);rows=[x.get('data',x) for x in rows];hits=[x for x in rows if x.get('text')==props[0]['text']]
if len(hits)!=1:raise SystemExit('readback mismatch')
(B/'batch-107-revision-receipts.json').write_text(json.dumps([{'stringId':215775,'translationId':hits[0]['id'],'text':hits[0]['text'],'verified':True}],ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/4/qa-checks?languageIds=sv&fileId=2371').get('data',[]);qa=[x.get('data',x) for x in qa];qa=[x for x in qa if x.get('stringId')==215775]
(B/'batch-107-revision-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'readBack':1,'qa':qa},ensure_ascii=False,indent=2))
