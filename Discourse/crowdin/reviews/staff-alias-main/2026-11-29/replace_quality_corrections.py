import json,os,time,urllib.request,urllib.error
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];base=Path('reviews/staff-alias-main/2026-11-29');batch=Path('original/batches/staff-alias-correction-preupload-current-20261129-141100');files=json.load(open(batch/'files.json'));source={s['id']:s for f in files for s in json.load(open(batch/f"file-{f['id']}-strings.json"))};props=json.load(open(base/'proposed-translations.json'));dec=json.load(open(base/'review-decisions.json'));changes={x['stringId'] for x in props if next(d for d in dec if d['stringId']==x['stringId'])['decision']=='quality-correction'}
def req(path,method='GET',body=None):
 d=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=d,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
def save(n,d): (base/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# QA the corrected strings before replacing the current suggestions.
corrections=[x for x in props if x['stringId'] in changes]
qa=req('/projects/152/translations/validate-qa-checks','POST',[{k:x[k] for k in ('stringId','languageId','text')} for x in corrections]);save('correction-qa-preflight.json',qa)
previous=json.load(open(base/'verified-translations.json'));history=[]
for p in corrections:
 if req(f"/projects/152/strings/{p['stringId']}")['data']['text']!=source[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 current=req(f"/projects/152/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);current=[x.get('data',x) for x in current];old=[x for x in current if x['id']==next(v['translationId'] for v in previous if v['stringId']==p['stringId'])]
 if not old:raise SystemExit('previous translation missing '+str(p['stringId']))
 old=old[0]
 if old['text']==p['text']:continue
 req(f"/projects/152/translations/{old['id']}",'DELETE');time.sleep(.3)
 new=req('/projects/152/translations','POST',p).get('data',{});history.append({'stringId':p['stringId'],'deletedTranslationId':old['id'],'oldText':old['text'],'newTranslationId':new.get('id'),'newText':p['text']});print('corrected',p['stringId'],flush=True);time.sleep(2)
save('quality-correction-receipts.json',history)
# Verify all replacements and both approval sets.
verified=[]
for p in corrections:
 rows=req(f"/projects/152/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];f=[x for x in rows if x.get('text')==p['text']]
 if not f:raise SystemExit('replacement failed '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'translationId':f[-1]['id'],'text':p['text']});time.sleep(.2)
save('verified-quality-corrections.json',verified)
old=json.load(open(base/'pre-upload-approvals.json'))
for f in files:
 now=req(f"/projects/152/approvals?fileId={f['id']}&languageId=sv&limit=500").get('data',[]);now=[x.get('data',x) for x in now]
 if {x['id'] for x in old[f['id']]}!={x['id'] for x in now}:raise SystemExit('approvals changed '+str(f['id']))
print('verified corrections',len(verified),'approvals unchanged')
