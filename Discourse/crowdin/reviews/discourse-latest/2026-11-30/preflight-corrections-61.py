import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');items=json.load(open(B/'latest-remaining-61-row-review.json'))['entries'];fix=[x for x in items if x['decision']=='revise']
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
 s=req(f"/projects/4/strings/{x['stringId']}")['data'];tr=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if s.get('branchId')!=785 or s.get('text')!=x['source'] or s.get('fileId')!=x['fileId']:raise SystemExit('source changed '+str(x['stringId']))
 if not any(t.get('id') in [z['id'] for z in x['existingTranslations']] and t.get('text') in [z['text'] for z in x['existingTranslations']] for t in tr):raise SystemExit('old suggestion changed '+str(x['stringId']))
 if any(t.get('text')==x['reviewedText'] for t in tr):raise SystemExit('corrected translation already exists '+str(x['stringId']))
 time.sleep(.1)
fids=sorted({x['fileId'] for x in fix});before={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids};(B/'corrections-61-pre-upload-approvals.json').write_text(json.dumps(before,ensure_ascii=False,indent=2)+'\n')
for x in fix:
 if any(a.get('stringId')==x['stringId'] for a in before[x['fileId']]):raise SystemExit('string already approved '+str(x['stringId']))
qa=req('/projects/4/translations/validate-qa-checks','POST',[{'stringId':x['stringId'],'languageId':'sv','text':x['reviewedText']} for x in fix]);(B/'corrections-61-crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'checked':len(fix),'approvalCounts':{k:len(v) for k,v in before.items()},'qa':qa},ensure_ascii=False))
