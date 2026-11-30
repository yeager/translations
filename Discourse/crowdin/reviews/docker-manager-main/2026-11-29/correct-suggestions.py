import json,os,time,urllib.request,urllib.error
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';TOKEN=os.environ['CROWDIN_TOKEN'];B=Path('reviews/docker-manager-main/2026-11-29')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    body=r.read();return json.loads(body) if body else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry limit')
def rows(r):return [x.get('data',x) for x in r.get('data',[])]
p=json.load(open(B/'proposed-translations.json'));ids={101098,144130,144854};targets=[x for x in p if x['stringId'] in ids]
for x in targets:
 live=req(f"/projects/24/strings/{x['stringId']}")['data']
 if not live:raise SystemExit('missing source')
 # ensure the source matches the reviewed original
 dec=next(d for d in json.load(open(B/'review-decisions.json')) if d['stringId']==x['stringId'])
 if live['text']!=dec['source']:raise SystemExit('source changed')
qa=req('/projects/24/translations/validate-qa-checks','POST',[{'stringId':x['stringId'],'languageId':'sv','text':x['text']} for x in targets]);(B/'correction-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print('correction QA',json.dumps(qa,ensure_ascii=False)[:3000])
rec=[]
for x in targets:
 candidates=rows(req(f"/projects/24/translations?languageId=sv&stringId={x['stringId']}&limit=100"))
 old=next((t for t in candidates if t.get('text')!=x['text']),None)
 if old:
  if old.get('user',{}).get('username')!='yeager':raise SystemExit('refusing to delete another translator suggestion')
  req(f"/projects/24/translations/{old['id']}",'DELETE');time.sleep(.4)
 body={'stringId':x['stringId'],'languageId':'sv','text':x['text']}
 if any(t.get('text')==x['text'] for t in candidates):
  rec.append({'stringId':x['stringId'],'replacedId':None,'newId':None,'text':x['text'],'alreadyPresent':True});continue
 d=req('/projects/24/translations','POST',body).get('data',{});rec.append({'stringId':x['stringId'],'replacedId':old.get('id') if old else None,'newId':d.get('id'),'text':x['text']});print('corrected',x['stringId'],d.get('id'),flush=True);time.sleep(2)
(B/'correction-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
for x in targets:
 found=[t for t in rows(req(f"/projects/24/translations?languageId=sv&stringId={x['stringId']}&limit=100")) if t.get('text')==x['text']]
 if not found:raise SystemExit('correction verify failed '+str(x['stringId']))
print('correction readback verified',len(targets))
