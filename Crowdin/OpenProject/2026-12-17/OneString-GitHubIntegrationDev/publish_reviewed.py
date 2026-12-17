#!/usr/bin/env python3
import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
from secretstorage import search_items
P=Path(__file__).parent;PID,FID=36223,7749;base='https://api.crowdin.com/api/v2';token=next(i.get_secret().decode() for i in search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
changes=json.loads((P/'reviewed-changes.json').read_text())['changes'];payload=json.loads((P/'qa-changed-payload.json').read_text());source={x['id']:x for x in json.loads((P/'all-source-strings-api.json').read_text())}
def req(method,path,body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(8):
  q=urllib.request.Request(base+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:
    raw=r.read();return json.loads(raw).get('data') if raw else None
  except urllib.error.HTTPError as e:
   msg=e.read().decode(errors='replace')[:400]
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code} {msg}')
 raise RuntimeError(f'retry limit {method} {path}')
def normalize(rows):return [x.get('data',x) for x in rows]
# Live checks: file active, no workflow, exact source revision and unchanged old target(s).
project=req('GET',f'/projects/{PID}');file=req('GET',f'/projects/{PID}/files/{FID}')
if project.get('workflowId') is not None or file.get('status')!='active' or file.get('branchId')!=7577:raise RuntimeError('project workflow/file status changed')
for sid,row in changes.items():
 s=req('GET',f'/projects/{PID}/strings/{sid}')
 if s.get('fileId')!=FID or s.get('revision')!=source[int(sid)]['revision'] or s.get('text')!=row['source']:raise RuntimeError('source changed '+sid)
 listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
 old=row['old'];oldforms=set(old.values()) if isinstance(old,dict) else set(old if isinstance(old,list) else [old])
 if row['operation']=='new':
  if listed:raise RuntimeError('new string already has target '+sid)
 elif any(x.get('text') not in oldforms for x in listed):raise RuntimeError('target changed '+sid)
# Process only payload after QA checks; addToTm disabled. Verify each created record and its current listing.
receipts=[]
for i,item in enumerate(payload,1):
 sid=item['stringId'];row=changes[str(sid)];cat=item.get('pluralCategoryName');listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
 if any(x.get('text')==item['text'] and x.get('pluralCategoryName')==cat for x in listed):raise RuntimeError('reviewed text unexpectedly already exists '+str(sid))
 body={'stringId':sid,'languageId':'sv-SE','text':item['text'],'addToTm':False}
 if cat:body['pluralCategoryName']=cat
 created=req('POST',f'/projects/{PID}/translations',body);tid=created['id'];time.sleep(.6)
 direct=req('GET',f'/projects/{PID}/translations/{tid}')
 if direct.get('id')!=tid or direct.get('text')!=item['text'] or direct.get('pluralCategoryName')!=cat:raise RuntimeError(f'direct readback mismatch {sid}/{cat}')
 listed=normalize(req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'))
 if not any(x.get('id')==tid and x.get('text')==item['text'] and x.get('pluralCategoryName')==cat for x in listed):raise RuntimeError(f'listing readback mismatch {sid}/{cat}')
 receipts.append({'projectId':PID,'fileId':FID,'stringId':sid,'identifier':row['identifier'],'operation':row['operation'],'pluralCategoryName':cat,'source':row['source'].get(cat) if isinstance(row['source'],dict) else row['source'],'translation':item['text'],'translationId':tid,'directReadback':'exact','languageReadback':'exact','addToTm':False})
 (P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print(f'verified form {i}/{len(payload)} ({sid}, {cat or "text"})',flush=True);time.sleep(.7)
(P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
