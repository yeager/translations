import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/yearly-review-main/2026-11-29')
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError(path)
fix={58373:'%{year}: Årets främsta användare',58405:'Lästid i timmar',58425:'Lästid i timmar',123208:'Offentliga kategorier att sammanfatta. Ett inlägg med statistik skapas för var och en av de 5 främsta kategorierna i listan. Lämna tomt om du vill använda de 5 främsta offentliga kategorierna.',123214:'Ta med medlemsaktivitet från privata kategorier eller kategorier där läsning är begränsad i sammanfattningen.'}
changes=[]
for sid,text in fix.items():
 s=req(f'/projects/89/strings/{sid}')['data'];t=req(f'/projects/89/translations?languageId=sv&stringId={sid}&limit=100').get('data',[])
 t=[x.get('data',x) for x in t]
 changes.append({'stringId':sid,'languageId':'sv','text':text,'addToTm':False})
 print('fresh',sid,repr(s.get('text')),[(x['id'],x['text']) for x in t])
 time.sleep(.5)
(base/'supplemental-corrections.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
pre=req('/projects/89/translations/validate-qa-checks','POST',[{k:x[k] for k in ('stringId','languageId','text')} for x in changes])
(base/'supplemental-qa-preflight.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n');print('preflight',json.dumps(pre,ensure_ascii=False))
rec=[]
for c in changes:
 r=req('/projects/89/translations','POST',c);d=r.get('data',r);rec.append({'stringId':c['stringId'],'text':c['text'],'translationId':d.get('id')});print('uploaded',c['stringId'],d.get('id'),flush=True);time.sleep(2)
(base/'supplemental-upload-receipts.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
ver=[]
for c in changes:
 rows=req(f"/projects/89/translations?languageId=sv&stringId={c['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];match=[x for x in rows if x.get('text')==c['text']]
 if not match:raise SystemExit('verification failed '+str(c['stringId']))
 ver.append({'stringId':c['stringId'],'text':c['text'],'translationId':match[0]['id']});time.sleep(.7)
(base/'supplemental-verification.json').write_text(json.dumps(ver,ensure_ascii=False,indent=2)+'\n')
qa=req('/projects/89/qa-checks?languageIds=sv&fileId=527&limit=500').get('data',[]);qa=[x.get('data',x) for x in qa];(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
pr=req('/projects/89/branches/525/languages/progress?limit=500').get('data',[]);pr=[x.get('data',x) for x in pr if x.get('data',x).get('languageId')=='sv'];(base/'post-upload-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
print('verified',len(ver),'qa',json.dumps(qa,ensure_ascii=False),'progress',json.dumps(pr,ensure_ascii=False))
