import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/versatile-banner-main/2026-11-29');batch=Path('original/batches/versatile-banner-main-preupload-current-20261129-151108');props=json.load(open(base/'proposed-translations.json'));source={x['id']:x for x in json.load(open(batch/'file-1148-strings.json'))}
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(name,data):(base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for p in props:
 if source[p['stringId']]['text']!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 if req(f"/projects/250/strings/{p['stringId']}")['data']['text']!=p['source']:raise SystemExit('live source changed '+str(p['stringId']))
 rows=req(f"/projects/250/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 if rows:raise SystemExit('translation appeared '+str(p['stringId']))
 time.sleep(.15)
old=req('/projects/250/approvals?fileId=1148&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old];save('pre-upload-approvals.json',old)
qa=req('/projects/250/translations/validate-qa-checks','POST',[{'stringId':p['stringId'],'languageId':'sv','text':p['translation']} for p in props]);save('crowdin-qa-preflight.json',qa)
print('preflight QA',json.dumps(qa,ensure_ascii=False)[:5000],flush=True)
receipts=[]
for p in props:
 row=req('/projects/250/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['translation']}).get('data',{})
 item={'stringId':p['stringId'],'translationId':row.get('id'),'text':p['translation']};receipts.append(item);save('upload-receipts.json',receipts);print('uploaded',p['stringId'],row.get('id'),flush=True);time.sleep(2)
verified=[]
for p in props:
 rows=req(f"/projects/250/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];matches=[x for x in rows if x.get('text')==p['translation']]
 if not matches:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'text':p['translation'],'translationId':matches[-1]['id']});time.sleep(.2)
save('verified-translations.json',verified)
pr=req('/projects/250/branches/1146/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=req('/projects/250/qa-checks?languageIds=sv&fileId=1148&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
now=req('/projects/250/approvals?fileId=1148&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now]
if {x['id'] for x in now}!={x['id'] for x in old}:raise SystemExit('approval state changed')
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'QA',len(qa),'approvals unchanged',flush=True)
