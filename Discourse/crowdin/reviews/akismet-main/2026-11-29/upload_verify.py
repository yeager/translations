import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/akismet-main/2026-11-29');batch=Path('original/batches/akismet-main-final-preupload-current-20261129-153733');props=json.load(open(base/'proposed-translations.json'));all_review=json.load(open(base/'review-decisions.json'));files=json.load(open(batch/'files.json'));source={x['id']:x for f in files for x in json.load(open(batch/f"file-{f['id']}-strings.json"))};fileids=[x['id'] for x in files]
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d):(base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
all_by={x['stringId']:x for x in all_review}
for p in props:
 if source[p['stringId']]['text']!=p['source'] or req(f"/projects/8/strings/{p['stringId']}")['data']['text']!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 current=req(f"/projects/8/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);current=[x.get('data',x) for x in current]
 if p['decision']=='quality-correction':
  expected={t['id'] for t in all_by[p['stringId']]['existingTranslations']}
  if not any(t['id'] in expected for t in current):raise SystemExit('expected existing suggestion absent '+str(p['stringId']))
 elif current:raise SystemExit('unexpected translation appeared '+str(p['stringId']))
 time.sleep(.15)
old={}
for fid in fileids:
 rows=req(f"/projects/8/approvals?fileId={fid}&languageId=sv&limit=500").get('data',[]);old[fid]=[x.get('data',x) for x in rows]
save('pre-upload-approvals.json',old)
qa=req('/projects/8/translations/validate-qa-checks','POST',[{'stringId':p['stringId'],'languageId':'sv','text':p['translation']} for p in props]);save('crowdin-qa-preflight.json',qa);print('QA preflight',json.dumps(qa,ensure_ascii=False)[:6500],flush=True)
receipts=[]
for p in props:
 row=req('/projects/8/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['translation']}).get('data',{})
 item={'stringId':p['stringId'],'fileId':p['fileId'],'translationId':row.get('id'),'text':p['translation'],'kind':p['decision']};receipts.append(item);save('upload-receipts.json',receipts);print('uploaded',p['decision'],p['stringId'],row.get('id'),flush=True);time.sleep(2)
verified=[]
for p in props:
 rows=req(f"/projects/8/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];hits=[x for x in rows if x.get('text')==p['translation']]
 if not hits:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'fileId':p['fileId'],'translationId':hits[-1]['id'],'text':p['translation'],'kind':p['decision']});time.sleep(.2)
save('verified-translations.json',verified)
pr=req('/projects/8/branches/304/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=[]
for fid in fileids:qa+=req(f"/projects/8/qa-checks?languageIds=sv&fileId={fid}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
for fid in fileids:
 now=req(f"/projects/8/approvals?fileId={fid}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in now}!={x['id'] for x in old[fid]}:raise SystemExit('approval state changed '+str(fid))
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'QA',len(qa),'approvals unchanged',flush=True)
