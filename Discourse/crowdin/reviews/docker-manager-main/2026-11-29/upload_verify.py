import json,os,time,urllib.request,urllib.error
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';TOKEN=os.environ['CROWDIN_TOKEN'];BASE=Path('reviews/docker-manager-main/2026-11-29')
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode()
 q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/json','Content-Type':'application/json'})
 for i in range(6):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry limit '+path)
def rows(result):return [x.get('data',x) for x in result.get('data',[])]
def save(name,obj): (BASE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
props=json.load(open(BASE/'proposed-translations.json'))
# all strings must still be untranslated before adding these proposals
for p in props:
 current=rows(req(f"/projects/24/translations?languageId=sv&stringId={p['stringId']}&limit=100"))
 if current:raise SystemExit('Existing translation appeared for '+str(p['stringId']))
# QA validation uses category for plural proposals
qa=[]
for p in props:
 item={'stringId':p['stringId'],'languageId':'sv','text':p['text']}
 if p.get('pluralCategoryName'):item['pluralCategoryName']=p['pluralCategoryName']
 qa.append(item)
pre=req('/projects/24/translations/validate-qa-checks','POST',qa);save('crowdin-qa-preflight.json',pre)
print('QA preflight:',json.dumps(pre,ensure_ascii=False)[:8000])
# preserve approval baseline by file
for fid in (354,766):save(f'pre-upload-approvals-{fid}.json',rows(req(f'/projects/24/approvals?fileId={fid}&languageId=sv&limit=500')))
if __name__=='__main__':
 import sys
 if len(sys.argv)>1 and sys.argv[1]=='upload':
  rec=[]
  for p in props:
   body={'stringId':p['stringId'],'languageId':'sv','text':p['text']}
   if p.get('pluralCategoryName'):body['pluralCategoryName']=p['pluralCategoryName']
   result=req('/projects/24/translations','POST',body).get('data',{})
   rec.append({'stringId':p['stringId'],'pluralCategoryName':p.get('pluralCategoryName'),'text':p['text'],'translationId':result.get('id')})
   save('upload-receipts.json',rec);print('submitted',p['stringId'],p.get('pluralCategoryName'),result.get('id'),flush=True);time.sleep(2)
  ver=[]
  for p in props:
   actual=rows(req(f"/projects/24/translations?languageId=sv&stringId={p['stringId']}&limit=100"))
   hit=[x for x in actual if x.get('text')==p['text'] and x.get('pluralCategoryName')==p.get('pluralCategoryName')]
   ver.append({'proposal':p,'verified':bool(hit),'matches':hit})
  save('post-upload-verification.json',ver)
  after=[]
  for fid in (354,766):after.append({'fileId':fid,'approvals':rows(req(f'/projects/24/approvals?fileId={fid}&languageId=sv&limit=500'))})
  save('post-upload-approvals.json',after)
  print('verified',sum(x['verified'] for x in ver),'/',len(ver),'approval snapshots saved')
