import json,os,time,urllib.error,urllib.request,glob
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/user-portfolio-main/2026-11-29');batch=Path(sorted(glob.glob('original/batches/user-portfolio-current-*'))[-1]);src=json.load(open(next(batch.glob('file-*-strings.json'))));src={x['id']:x for x in src}
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
props=json.load(open(base/'proposed-translations.json'))
for p in props:
 live=req(f"/projects/248/strings/{p['stringId']}")['data']
 if live['text']!=src[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 if req(f"/projects/248/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data'):raise SystemExit('already translated '+str(p['stringId']))
 time.sleep(.3)
old=req('/projects/248/approvals?fileId=1144&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old];(base/'pre-upload-approvals.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/248/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text')} for p in props]);(base/'crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');
receipts=[]
for p in props:
 d=req('/projects/248/translations','POST',p).get('data',{});receipts.append({'stringId':p['stringId'],'text':p['text'],'translationId':d.get('id')});print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
(base/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');verified=[]
for p in props:
 rows=req(f"/projects/248/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];matches=[x for x in rows if x.get('text')==p['text']]
 if not matches:raise SystemExit('verify failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'text':p['text'],'translationId':matches[-1]['id']});time.sleep(.5)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n');progress=req('/projects/248/branches/1142/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n');qa=req('/projects/248/qa-checks?languageIds=sv&fileId=1144&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');now=req('/projects/248/approvals?fileId=1144&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now];assert {x['id'] for x in old}=={x['id'] for x in now},'approvals changed';print('verified',len(verified),'progress',json.dumps(progress,ensure_ascii=False),'qa',len(qa),'approvals unchanged')
