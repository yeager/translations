import json, os, time, urllib.error, urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2'; token=os.environ['CROWDIN_TOKEN']
base=Path('reviews/custom-header-links-main/2026-11-29'); batch=Path('original/batches/custom-header-links-preupload-current-20261129-141842')
source={x['id']:x for x in json.load(open(batch/'file-1172-strings.json'))}
props=json.load(open(base/'proposed-translations.json'))
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:
    time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(name,data): (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# Verify this batch still matches latest source and all proposed translations are absent.
for p in props:
 live=req(f"/projects/262/strings/{p['stringId']}")['data']
 if live['text']!=source[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 existing=req(f"/projects/262/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 if existing:raise SystemExit('translation appeared since review '+str(p['stringId']))
 time.sleep(.25)
old=req('/projects/262/approvals?fileId=1172&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old];save('pre-upload-approvals.json',old)
qa=req('/projects/262/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text')} for p in props]);save('crowdin-qa-preflight.json',qa)
receipts=[]
for p in props:
 d=req('/projects/262/translations','POST',p).get('data',{});receipts.append({'stringId':p['stringId'],'text':p['text'],'translationId':d.get('id')});print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/262/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];ok=[x for x in rows if x.get('text')==p['text']]
 if not ok:raise SystemExit('verify failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':ok[-1]['id']});time.sleep(.3)
save('verified-translations.json',verified)
pr=req('/projects/262/branches/1170/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=req('/projects/262/qa-checks?languageIds=sv&fileId=1172&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
now=req('/projects/262/approvals?fileId=1172&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now];assert {x['id'] for x in old}=={x['id'] for x in now},'approvals changed'
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'qa-count',len(qa),'approvals unchanged',flush=True)
