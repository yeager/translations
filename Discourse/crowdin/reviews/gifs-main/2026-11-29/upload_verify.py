import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
base=Path('reviews/gifs-main/2026-11-29');batch=Path('original/batches/gifs-main-preupload-current-20261129-145007')
props=json.load(open(base/'proposed-translations.json')); live={x['id']:x for x in json.load(open(batch/'file-1048-strings.json'))}; files=json.load(open(batch/'files.json'))
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(name,data): (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# Revalidate every source and target immediately before submission.
for p in props:
 if live[p['stringId']]['text']!=p['source']:raise SystemExit(f"source changed {p['stringId']}")
 existing=req(f"/projects/200/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 if existing:raise SystemExit(f"translation appeared since review {p['stringId']}")
 time.sleep(.15)
old=req('/projects/200/approvals?fileId=1048&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old];save('pre-upload-approvals.json',old)
qa=req('/projects/200/translations/validate-qa-checks','POST',[{'stringId':p['stringId'],'languageId':'sv','text':p['translation']} for p in props]);save('crowdin-qa-preflight.json',qa)
print('preflight qa:',json.dumps(qa,ensure_ascii=False)[:5000],flush=True)
# Post the preflighted text as suggestions. Respect API rate limits and pace requests.
receipts=[]
for p in props:
 body={'stringId':p['stringId'],'languageId':'sv','text':p['translation']}
 d=req('/projects/200/translations','POST',body).get('data',{})
 receipts.append({'stringId':p['stringId'],'text':p['translation'],'translationId':d.get('id')})
 print('uploaded',p['stringId'],d.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/200/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];found=[x for x in rows if x.get('text')==p['translation']]
 if not found:raise SystemExit(f"verification failed {p['stringId']}")
 verified.append({'stringId':p['stringId'],'translationId':found[-1]['id'],'text':p['translation']});time.sleep(.2)
save('verified-translations.json',verified)
pr=req('/projects/200/branches/1046/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=req('/projects/200/qa-checks?languageIds=sv&fileId=1048&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
now=req('/projects/200/approvals?fileId=1048&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now]
if {x['id'] for x in old}!={x['id'] for x in now}:raise SystemExit('existing approvals changed unexpectedly')
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'qa-count',len(qa),'approvals unchanged',flush=True)
