import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/shared-edits-main/2026-11-29');batch=Path('original/batches/shared-edits-preupload-current-20261129-144042');files=json.load(open(batch/'files.json'));source={s['id']:s for f in files for s in json.load(open(batch/f"file-{f['id']}-strings.json"))};props=json.load(open(base/'proposed-translations.json'));dec={x['stringId']:x for x in json.load(open(base/'review-decisions.json'))};corrections={i for i,x in dec.items() if x['decision']=='quality-correction'}
oldtext={59191:'Redigerad av: %{users}',59193:'Aktivera delad, samverkande, redigering på angivna inlägg.',59181:'Aktivera delade redigeringar',59183:'Inaktivera delade redigeringar',59187:'Redigera inlägg genom samarbete'}
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d): (base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
new=[p for p in props if p['stringId'] not in corrections]
fix=[p for p in props if p['stringId'] in corrections]
# Check source and translation state before submission.
for p in props:
 if req(f"/projects/137/strings/{p['stringId']}")['data']['text']!=source[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 rows=req(f"/projects/137/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 if p['stringId'] in corrections:
  if not any(x.get('text')==oldtext[p['stringId']] for x in rows):raise SystemExit('expected existing approved source translation missing '+str(p['stringId']))
 else:
  if rows:raise SystemExit('translation appeared since review '+str(p['stringId']))
 time.sleep(.15)
old={}
for f in files:
 a=req(f"/projects/137/approvals?fileId={f['id']}&languageId=sv&limit=500").get('data',[]);old[f['id']]=[x.get('data',x) for x in a]
save('pre-upload-approvals.json',old)
qa=req('/projects/137/translations/validate-qa-checks','POST',[{k:p[k] for k in ('stringId','languageId','text')} for p in props]);save('crowdin-qa-preflight.json',qa)
receipts=[]
for kind,items in [('new',new),('correction',fix)]:
 for p in items:
  d=req('/projects/137/translations','POST',p).get('data',{});receipts.append({'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'kind':kind});print('uploaded',kind,p['stringId'],d.get('id'),flush=True);time.sleep(2)
save('upload-receipts.json',receipts)
verified=[]
for p in props:
 rows=req(f"/projects/137/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];found=[x for x in rows if x.get('text')==p['text']]
 if not found:raise SystemExit('verification failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'translationId':found[-1]['id'],'text':p['text'],'kind':'correction' if p['stringId'] in corrections else 'new'});time.sleep(.2)
save('verified-translations.json',verified)
pr=req('/projects/137/branches/645/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];save('post-upload-progress.json',pr)
qa=[]
for f in files:qa+=req(f"/projects/137/qa-checks?languageIds=sv&fileId={f['id']}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];save('post-upload-qa.json',qa)
for f in files:
 now=req(f"/projects/137/approvals?fileId={f['id']}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in old[f['id']]}!={x['id'] for x in now}:raise SystemExit('approval IDs changed '+str(f['id']))
print('verified',len(verified),'progress',json.dumps(pr,ensure_ascii=False),'QA failures',len(qa),'existing approvals unchanged',flush=True)
