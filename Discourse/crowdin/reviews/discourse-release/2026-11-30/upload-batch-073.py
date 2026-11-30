import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    raw=r.read();return json.loads(raw) if raw else {}
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:1000]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while 1:
  r=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[x.get('data',x) for x in r.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
forms=json.load(open(B/'batch-073-proposed.json'));old=json.load(open(B/'batch-073-pre-upload-approvals.json'))
pending=[];retained=[]
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data']
 src=s.get('text');src=src.get(p.get('pluralCategoryName')) if isinstance(src,dict) else src
 if s.get('branchId')!=244 or s.get('fileId')!=248 or src!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 tr=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 same=[x for x in tr if x.get('pluralCategoryName')==p.get('pluralCategoryName')] if p.get('pluralCategoryName') else tr
 hits=[x for x in same if x.get('text')==p['text']]
 if hits:retained.append({'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':hits[0]['id'],'verified':True})
 elif same:raise SystemExit('different translation appeared; needs review '+str(p['stringId'])+'/'+str(p.get('pluralCategoryName')))
 else:pending.append(p)
 time.sleep(.1)
(B/'batch-073-upload-retained-forms.json').write_text(json.dumps(retained,ensure_ascii=False,indent=2)+'\n')
receipts=list(retained)
for p in pending:
 body={'stringId':p['stringId'],'languageId':'sv','text':p['text']}
 if p.get('pluralCategoryName'):body['pluralCategoryName']=p['pluralCategoryName']
 d=req('/projects/4/translations','POST',body).get('data',{})
 item={'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':d.get('id')};receipts.append(item)
 (B/'batch-073-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
 print('submitted',item['stringId'],item['pluralCategoryName'],item['translationId'],flush=True);time.sleep(2)
verified=[]
for p in forms:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");same=[x for x in trs if x.get('pluralCategoryName')==p.get('pluralCategoryName')] if p.get('pluralCategoryName') else trs;hits=[x for x in same if x.get('text')==p['text']]
 if not hits:raise SystemExit('readback failed '+str(p['stringId'])+'/'+str(p.get('pluralCategoryName')))
 verified.append({'stringId':p['stringId'],'text':p['text'],'pluralCategoryName':p.get('pluralCategoryName'),'translationId':hits[0]['id'],'verified':True,'isPreTranslated':hits[0].get('isPreTranslated')})
 time.sleep(.12)
(B/'batch-073-post-upload-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
after={'248':rows('/projects/4/approvals?fileId=248&languageId=sv')};(B/'batch-073-post-upload-approvals.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
if {x['id'] for x in old['248']}!={x['id'] for x in after['248']}:raise SystemExit('approval set changed')
print('verified',len(verified),'/',len(forms),'forms; approvals unchanged',len(after['248']),flush=True)
