#!/usr/bin/env python3
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
from secretstorage import search_items
P=Path(__file__).parent;PID,FID=36223,7665;base='https://api.crowdin.com/api/v2'
rows=json.loads((P/'reviewed-delta.json').read_text());source_rows=json.loads((P/'all-source-strings-api.json').read_text());source_by_id={x['id']:x for x in source_rows}
token=next(i.get_secret().decode() for i in search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
def req(method,path,body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(8):
  q=urllib.request.Request(base+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    raw=r.read();return json.loads(raw).get('data') if raw else None
  except urllib.error.HTTPError as e:
   msg=e.read().decode(errors='replace')[:400]
   if e.code==429 or e.code>=500:
    time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code} {msg}')
 raise RuntimeError(f'retry limit {method} {path}')
def normalize(arr):return [x.get('data',x) for x in arr]
# Live preflight: current project/file/workflow, progress, source revisions, and old Swedish targets.
project=req('GET',f'/projects/{PID}');file=req('GET',f'/projects/{PID}/files/{FID}')
if project.get('workflowId') is not None or file.get('status')!='active':raise RuntimeError('project workflow or file status changed')
progress=normalize(req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=100&offset=0'))
fp=next((x for x in progress if x.get('fileId')==FID),None)
if not fp:raise RuntimeError('missing current Swedish file progress')
checks=[]
for row in rows:
 s=req('GET',f"/projects/{PID}/strings/{row['stringId']}")
 if s.get('fileId')!=FID or s.get('revision')!=row['revision'] or s.get('text')!=row['source'] or s.get('isHidden') or s.get('isDuplicate'):
  raise RuntimeError(f"source changed, hidden, or moved: {row['stringId']}")
 listed=normalize(req('GET',f"/projects/{PID}/translations?stringId={row['stringId']}&languageId=sv-SE&limit=100"))
 current={x.get('pluralCategoryName'):x.get('text') for x in listed}
 expected=row['oldTranslation']
 if row['operation']=='new':
  if listed:raise RuntimeError(f"expected untranslated string now has a translation: {row['stringId']}")
 else:
  forms=expected if isinstance(expected,dict) else {'text':expected}
  # Crowdin plain strings use no plural category, plural strings use their named categories.
  for form,text in forms.items():
   cat=form if isinstance(expected,dict) else None
   if text not in [x.get('text') for x in listed if x.get('pluralCategoryName')==cat]:
    raise RuntimeError(f"old translation changed since review: {row['stringId']}/{form}")
 checks.append({'stringId':s['id'],'revision':s['revision'],'sourceExact':True,'operation':row['operation'],'existingTranslations':len(listed)})
pre={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{'id':PID,'name':project.get('name'),'workflowId':project.get('workflowId')},'file':{k:file.get(k) for k in ['id','name','path','status','type','branchId']},'progress':fp,'strings':checks}
(P/'preupload-live-state.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
# Send one form at a time, read the created record directly and confirm it is present in the language listing.
receipts=[];blockers=[]
for i,row in enumerate(rows,1):
 sid=row['stringId'];trans=row['translation'] if isinstance(row['translation'],dict) else {'text':row['translation']}
 for form,text in trans.items():
  cat=form if isinstance(row['translation'],dict) else None
  listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
  match=next((x for x in listed if x.get('text')==text and x.get('pluralCategoryName')==cat),None)
  if match:
   tid=match['id'];status='exact-existing-translation'
  else:
   body={'stringId':sid,'languageId':'sv-SE','text':text,'addToTm':False}
   if cat:body['pluralCategoryName']=cat
   try:
    created=req('POST',f'/projects/{PID}/translations',body);tid=created['id'];status='uploaded'
   except RuntimeError as err:
    if 'Duplicate translation' not in str(err):raise
    listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
    match=next((x for x in listed if x.get('text')==text and x.get('pluralCategoryName')==cat),None)
    if match:tid=match['id'];status='duplicate-recovered-exact'
    else:
     blockers.append({'stringId':sid,'identifier':row['identifier'],'pluralForm':cat,'text':text,'reason':str(err)})
     (P/'upload-blockers.json').write_text(json.dumps(blockers,ensure_ascii=False,indent=2)+'\n');print('blocked',sid,cat,flush=True);continue
  time.sleep(.5)
  direct=req('GET',f'/projects/{PID}/translations/{tid}')
  if direct.get('id')!=tid or direct.get('text')!=text or direct.get('pluralCategoryName')!=cat:
   raise RuntimeError(f'direct readback mismatch: {sid}/{cat}')
  listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
  if not any(x.get('id')==tid and x.get('text')==text and x.get('pluralCategoryName')==cat for x in listed):
   raise RuntimeError(f'language listing mismatch: {sid}/{cat}')
  receipts.append({'projectId':PID,'fileId':FID,'stringId':sid,'identifier':row['identifier'],'operation':row['operation'],'pluralCategoryName':cat,'source':row['source'][cat] if isinstance(row['source'],dict) else row['source'],'translation':text,'translationId':tid,'directReadback':'exact','languageReadback':'exact','status':status})
  (P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');time.sleep(.65)
 print(f'verified string {i}/{len(rows)}; forms {len(receipts)}',flush=True)
# Fresh component/project status and QA issues after all writes.
project_after=req('GET',f'/projects/{PID}');file_after=req('GET',f'/projects/{PID}/files/{FID}')
allp=[];off=0
while True:
 d=normalize(req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=100&offset={off}'));allp.extend(d)
 if len(d)<100:break
 off+=100
fp_after=next(x for x in allp if x.get('fileId')==FID)
qa=normalize(req('GET',f'/projects/{PID}/qa-checks?fileId={FID}&languageIds=sv-SE&limit=100'))
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{'id':PID,'name':project_after.get('name'),'workflowId':project_after.get('workflowId')},'file':file_after,'progress':fp_after,'projectProgress':{'filesWithProgress':len(allp),'missingPhrases':sum(x['phrases']['total']-x['phrases']['translated'] for x in allp),'incompleteFiles':sum(x['phrases']['translated']<x['phrases']['total'] for x in allp),'totalPhrases':sum(x['phrases']['total'] for x in allp),'translatedPhrases':sum(x['phrases']['translated'] for x in allp)},'qaIssues':qa,'receipts':receipts,'blockers':blockers}
(P/'component-after.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(P/'qa-after.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'forms':len(receipts),'blockers':len(blockers),'allReadbacksExact':all(x['directReadback']==x['languageReadback']=='exact' for x in receipts),'progress':fp_after,'projectProgress':report['projectProgress'],'qaIssues':len(qa)},ensure_ascii=False,indent=2))
