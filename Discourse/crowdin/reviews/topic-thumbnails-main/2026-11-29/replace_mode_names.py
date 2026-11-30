import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];b=Path('reviews/topic-thumbnails-main/2026-11-29');batch=Path('original/batches/topic-thumbnails-correction-preupload-current-20261129-142357');src={x['id']:x for x in json.load(open(batch/'file-1132-strings.json'))};props=[x for x in json.load(open(b/'proposed-translations.json')) if x['stringId'] in (146160,146168)];
def req(path,method='GET',body=None):
 d=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(A+path,data=d,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
qa=req('/projects/242/translations/validate-qa-checks','POST',[{k:x[k] for k in ('stringId','languageId','text')} for x in props]);(b/'correction-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n');verified=[];oldall=json.load(open(b/'verified-translations.json'))
for p in props:
 if req(f"/projects/242/strings/{p['stringId']}")['data']['text']!=src[p['stringId']]['text']:raise SystemExit('source changed')
 row=next(x for x in oldall if x['stringId']==p['stringId']);req(f"/projects/242/translations/{row['translationId']}",'DELETE');time.sleep(.3);new=req('/projects/242/translations','POST',p)['data'];print('corrected',p['stringId'],new['id'],flush=True);verified.append({'stringId':p['stringId'],'deletedTranslationId':row['translationId'],'translationId':new['id'],'text':p['text']});time.sleep(2)
(b/'mode-correction-receipts.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
# Verify all 17 final texts, progress, post QA, and unchanged approvals.
allp=json.load(open(b/'proposed-translations.json'));out=[]
for p in allp:
 rows=req(f"/projects/242/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];found=[x for x in rows if x.get('text')==p['text']]
 if not found:raise SystemExit('failed '+str(p['stringId']))
 out.append({'stringId':p['stringId'],'translationId':found[-1]['id'],'text':p['text']});time.sleep(.2)
(b/'verified-translations.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
pr=req('/projects/242/branches/1130/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];(b/'post-upload-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
qa=[]
for f in json.load(open(batch/'files.json')):qa+=req(f"/projects/242/qa-checks?languageIds=sv&fileId={f['id']}&limit=500").get('data',[])
qa=[x.get('data',x) for x in qa];(b/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
old=json.load(open(b/'pre-upload-approvals.json'));now=req('/projects/242/approvals?fileId=1132&languageId=sv&limit=500').get('data',[]);now=[x.get('data',x) for x in now];assert {x['id'] for x in old}=={x['id'] for x in now}
print('verified',len(out),'progress',pr[0]['phrases'],'QA',len(qa),'approvals unchanged')
