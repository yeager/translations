import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');items=json.load(open(B/'latest-remaining-row-review.json'))['entries'];fix=[x for x in items if x['decision']=='revise']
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
 s=req(f"/projects/4/strings/{x['stringId']}")['data'];trs=rows(f"/projects/4/translations?languageId=sv&stringId={x['stringId']}")
 if s.get('branchId')!=785 or s.get('fileId')!=x['fileId'] or s.get('text')!=x['source']:raise SystemExit('source changed '+str(x['stringId']))
 if not any(t.get('id')==x['oldTranslationId'] and t.get('text')==x['oldText'] for t in trs):raise SystemExit('old translation changed '+str(x['stringId']))
 if any(t.get('text')==x['reviewedText'] for t in trs):raise SystemExit('correction already exists '+str(x['stringId']))
 time.sleep(.15)
fids=sorted({x['fileId'] for x in fix});approval={fid:rows(f'/projects/4/approvals?fileId={fid}&languageId=sv') for fid in fids}
(B/'corrections-009-pre-upload-approvals.json').write_text(json.dumps(approval,ensure_ascii=False,indent=2)+'\n')
for x in fix:
 if any(a.get('stringId')==x['stringId'] or a.get('translationId')==x['oldTranslationId'] for a in approval[x['fileId']]):raise SystemExit('existing translation is approved; do not replace '+str(x['stringId']))
qa=req('/projects/4/translations/validate-qa-checks','POST',[{'stringId':x['stringId'],'languageId':'sv','text':x['reviewedText']} for x in fix]);(B/'corrections-009-crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'freshSourceAndCurrentTranslationChecks':len(fix),'approvalCounts':{k:len(v) for k,v in approval.items()},'qa':qa},ensure_ascii=False))
