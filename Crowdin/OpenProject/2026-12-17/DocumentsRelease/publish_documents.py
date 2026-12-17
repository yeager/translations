import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'reviewed-delta.json').read_text())
project_id,file_id=36223,8757
base='https://api.crowdin.com/api/v2'
items=secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items()
token=next(i.get_secret().decode() for i in items if i.get_attributes().get('service')=='crowdin')
def req(method,path,body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(7):
  q=urllib.request.Request(base+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=45) as r:
    raw=r.read();return json.loads(raw).get('data') if raw else None
  except urllib.error.HTTPError as e:
   msg=e.read().decode(errors='replace')[:300]
   if e.code==429 or e.code>=500:
    time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code} {msg}')
 raise RuntimeError(f'retry limit {method} {path}')
# Fresh project, file, and every reviewed source string immediately before any write.
project=req('GET',f'/projects/{project_id}')
files=[]
offset=0
while True:
 page=req('GET',f'/projects/{project_id}/files?limit=500&offset={offset}')
 files.extend(x.get('data',x) for x in page)
 if len(page)<500: break
 offset+=500
file=next((x for x in files if x.get('id')==file_id),None)
if not file or file.get('status')!='active': raise RuntimeError('file no longer active')
if project.get('workflowId') is not None: raise RuntimeError('workflow changed; re-review required')
pre={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{'id':project_id,'name':project.get('name'),'workflowId':project.get('workflowId')},'file':{k:file.get(k) for k in ('id','name','path','status','type','revision','progress')},'strings':[]}
for row in rows:
 s=req('GET',f"/projects/{project_id}/strings/{row['stringId']}")
 if s.get('text')!=row['source'] or s.get('revision')!=row['revision'] or s.get('fileId')!=file_id or s.get('isHidden') or s.get('isDuplicate'):
  raise RuntimeError(f"source changed or not visible: {row['stringId']}")
 pre['strings'].append({'stringId':s['id'],'revision':s['revision'],'translationIdBefore':row.get('oldTranslationId')})
(p/'preupload-live-state.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
receipts=json.loads((p/'upload-receipts.json').read_text()) if (p/'upload-receipts.json').exists() else []
done={(x['stringId'],x['text']) for x in receipts}
for i,row in enumerate(rows,1):
 sid=row['stringId']; text=row['translation']
 if (sid,text) in done: continue
 existing=req('GET',f'/projects/{project_id}/translations?stringId={sid}&languageId=sv-SE&limit=100')
 match=next((z for x in existing for z in [x.get('data',x)] if z.get('text')==text and z.get('pluralCategoryName') is None),None)
 if match:
  tid=match['id'];status='exact-existing-translation'
 else:
  try:
   created=req('POST',f'/projects/{project_id}/translations',{'stringId':sid,'languageId':'sv-SE','text':text,'addToTm':False})
   tid=created['id'];status='uploaded'
  except RuntimeError as err:
   if 'Duplicate translation' in str(err):
    blocked={'stringId':sid,'identifier':row['identifier'],'text':text,'reason':str(err)}
    bp=p/'upload-blockers.json'; b=json.loads(bp.read_text()) if bp.exists() else []; b.append(blocked);bp.write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
    print('blocked duplicate',sid,flush=True);continue
   raise
 time.sleep(.6)
 direct=req('GET',f'/projects/{project_id}/translations/{tid}')
 if direct.get('text')!=text or direct.get('id')!=tid:
  raise RuntimeError(f'readback mismatch: {sid}')
 # Verify the currently exposed active translation where the API lists it.
 current=req('GET',f'/projects/{project_id}/translations?stringId={sid}&languageId=sv-SE&limit=100')
 active=[x.get('data',x) for x in current]
 receipts.append({'projectId':project_id,'fileId':file_id,'stringId':sid,'identifier':row['identifier'],'operation':row['operation'],'text':text,'translationId':tid,'directReadback':'exact','languageRecords':len(active),'activeHasExactText':any(x.get('text')==text for x in active),'status':status})
 (p/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');done.add((sid,text))
 print(f"verified {i}/{len(rows)}: {sid}",flush=True)
 time.sleep(.7)
# Fresh file and project summary after the writes.
after_file=req('GET',f'/projects/{project_id}/files/{file_id}')
after_project=req('GET',f'/projects/{project_id}')
progress=[]; off=0
while True:
 page=req('GET',f'/projects/{project_id}/languages/sv-SE/progress?limit=100&offset={off}')
 progress.extend(x.get('data',x) for x in page)
 if len(page)<100: break
 off+=100
file_progress=next((x for x in progress if x.get('fileId')==file_id),None)
(p/'component-after.json').write_text(json.dumps({'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'file':after_file,'progress':file_progress,'project':after_project,'receipts':receipts},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploadedOrMatched':len(receipts),'allDirectReadbacksExact':all(x['directReadback']=='exact' for x in receipts),'allCurrentRecordsExact':all(x['activeHasExactText'] for x in receipts),'afterProgress':after_file.get('progress')},ensure_ascii=False,indent=2))
