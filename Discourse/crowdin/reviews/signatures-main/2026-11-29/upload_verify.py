import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/signatures-main/2026-11-29')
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
props=json.load(open(base/'proposed-translations.json'))
expected_old={58563:'Aktivera signaturer',58565:'Se användarsignaturer under inlägg',58569:'Aktivera användarskapade signaturer under inlägg?',60099:'Gör signaturer synliga som standard. Detta gör signaturer synliga även för anonyma besökare.'}
for sid,txt in expected_old.items():
 rows=req(f'/projects/95/translations?languageId=sv&stringId={sid}&limit=100').get('data',[]);rows=[x.get('data',x) for x in rows]
 if not any(x.get('text')==txt for x in rows):raise SystemExit(f'baseline changed for {sid}')
 time.sleep(.5)
old=req('/projects/95/approvals?fileId=543&languageId=sv&limit=500').get('data',[]);old2=req('/projects/95/approvals?fileId=545&languageId=sv&limit=500').get('data',[]);old=[x.get('data',x) for x in old+old2];(base/'pre-upload-approvals.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
receipts=[]
for p in props:
 body={k:p[k] for k in ('stringId','languageId','text')};
 if p.get('pluralCategoryName'):body['pluralCategoryName']=p['pluralCategoryName']
 result=req('/projects/95/translations','POST',body);d=result.get('data',result);receipts.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':d.get('id'),'response':d});print('uploaded',p['stringId'],p.get('pluralCategoryName',''),d.get('id'),flush=True);time.sleep(2)
(base/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
verified=[]
for p in props:
 rows=req(f"/projects/95/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows]
 ok=[x for x in rows if x.get('text')==p['text'] and (not p.get('pluralCategoryName') or x.get('pluralCategoryName')==p['pluralCategoryName'])]
 if not ok:raise SystemExit(f"VERIFY FAILED {p['stringId']} {p.get('pluralCategoryName')}")
 verified.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':ok[-1]['id']});time.sleep(.5)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
progress=req('/projects/95/branches/541/languages/progress?limit=500').get('data',[]);progress=[x.get('data',x) for x in progress if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
for fid in (543,545):
 qa=req(f'/projects/95/qa-checks?languageIds=sv&fileId={fid}&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];(base/f'post-upload-qa-{fid}.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
now=[]
for fid in (543,545):now += req(f'/projects/95/approvals?fileId={fid}&languageId=sv&limit=500').get('data',[])
now=[x.get('data',x) for x in now];assert {x['id'] for x in old}=={x['id'] for x in now},'approval list changed'
print('verified',len(verified),'progress',json.dumps(progress,ensure_ascii=False),'approval sets unchanged')
