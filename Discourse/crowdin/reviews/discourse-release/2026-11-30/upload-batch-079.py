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
forms=json.load(open(B/'batch-079-proposed.json'));old=json.load(open(B/'batch-079-pre-upload-approvals.json'))['248'];approved={a.get('translationId') for a in old};receipts=[]
for p in forms:
 s=req(f"/projects/4/strings/{p['stringId']}")['data']
 if s.get('branchId')!=244 or s.get('fileId')!=248 or s.get('text')!=p['source']:raise SystemExit('source changed '+str(p['stringId']))
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}")
 if p.get('retainExisting'):
  hits=[t for t in trs if t.get('text')==p['text'] and t.get('isPreTranslated')]
  if len(hits)!=1 or len(trs)!=1:raise SystemExit('retained TM changed '+str(p['stringId']))
  receipt={'stringId':p['stringId'],'translationId':hits[0]['id'],'text':p['text'],'retained':True}
 elif p.get('replaceExisting'):
  c=p['replaceExisting'];oldhits=[t for t in trs if t.get('id')==c['translationId'] and t.get('text')==c['oldText'] and t.get('isPreTranslated')]
  if len(oldhits)!=1 or c['translationId'] in approved:raise SystemExit('replacement candidate changed or approved '+str(p['stringId']))
  exact=[t for t in trs if t.get('text')==p['text']]
  if exact:
   if len(exact)!=1:raise SystemExit('duplicate replacement target '+str(p['stringId']))
   d=exact[0]
  else:
   d=req('/projects/4/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['text']}).get('data',{});time.sleep(2)
  receipt={'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'supersedesUnapprovedTMTranslationId':c['translationId'],'oldText':c['oldText'],'oldTMSuggestionRetained':True,'retained':False}
 else:
  exact=[t for t in trs if t.get('text')==p['text']]
  if exact:
   if len(exact)!=1:raise SystemExit('duplicate exact translation '+str(p['stringId']))
   d=exact[0];receipt={'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'retained':True}
  else:
   if trs:raise SystemExit('translation appeared with different text; review needed '+str(p['stringId']))
   d=req('/projects/4/translations','POST',{'stringId':p['stringId'],'languageId':'sv','text':p['text']}).get('data',{})
   receipt={'stringId':p['stringId'],'translationId':d.get('id'),'text':p['text'],'retained':False};time.sleep(2)
 receipts.append(receipt);(B/'batch-079-upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('submitted/retained',p['stringId'],receipt['translationId'],flush=True)
verified=[]
for p in forms:
 trs=rows(f"/projects/4/translations?languageId=sv&stringId={p['stringId']}");hits=[t for t in trs if t.get('text')==p['text']]
 if len(hits)!=1:raise SystemExit('readback failed or duplicate '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'translationId':hits[0]['id'],'text':hits[0]['text'],'verified':True,'isPreTranslated':hits[0].get('isPreTranslated')});time.sleep(.12)
(B/'batch-079-post-upload-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
after=rows('/projects/4/approvals?fileId=248&languageId=sv');(B/'batch-079-post-upload-approvals.json').write_text(json.dumps({'248':after},ensure_ascii=False,indent=2)+'\n')
if {a['id'] for a in old}!={a['id'] for a in after}:raise SystemExit('approval set changed')
print(f'verified {len(verified)}/{len(forms)}; approval count unchanged {len(after)}',flush=True)
