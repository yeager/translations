import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=288872;FID=16;BASE='https://api.crowdin.com/api/v2';token=next(i.get_secret().decode() for i in secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
payload=json.load(open(D/'upload-payload.json'));new_ids=set()
for f in sorted(D.glob('translations-batch-*.json')):new_ids.update(map(int,json.load(open(f))))
pre=json.load(open(D/'preupload-live-state.json'));live=json.load(open(D/'preupload-live-state.json'));snapshot=json.load(open(D/'new-string-live-check.json'));qa=json.load(open(D/'crowdin-qa-preupload.json'))
assert live['component']['status']=='active' and live['project']['workflowId'] is None and live['component']['workflowId'] is None
assert snapshot['sourceStillExactAndActive'] and snapshot['targetStillUntranslated'] and snapshot['checkedNewStrings']==len(new_ids)==185
assert qa['issueCount']==0 and qa['payloadForms']==len(payload)==1729
receipts_path=D/'upload-receipts.json';receipts=json.load(open(receipts_path)) if receipts_path.exists() else []
done={(x['stringId'],x.get('pluralCategoryName'),x['text']) for x in receipts}
def req(method,path,body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(10):
  q=urllib.request.Request(BASE+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=90) as r:
    raw=r.read();x=json.loads(raw) if raw else None;return x.get('data',x) if isinstance(x,dict) else x
  except urllib.error.HTTPError as e:
   msg=e.read().decode(errors='replace')
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(60,2**n)));continue
   if e.code==400 and 'Duplicate translation' in msg:raise RuntimeError('DUPLICATE_TRANSLATION')
   raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+msg[:400])
 raise RuntimeError('retry limit '+method+' '+path)
for i,row in enumerate(payload,1):
 sid=int(row['stringId']);category=row.get('pluralCategoryName');text=row['text'];key=(sid,category,text)
 if key in done:
  pending=next((x for x in receipts if (x['stringId'],x.get('pluralCategoryName'),x['text'])==key and not x.get('directReadbackExact')),None)
  if pending:
   saved=req('GET',f"/projects/{PID}/translations/{pending['translationId']}")
   if saved.get('text')!=text or saved.get('pluralCategoryName')!=category:raise RuntimeError(f"pending readback mismatch for {sid}/{category}")
   pending['directReadbackExact']=True;pending['qaIssuesStatus']=saved.get('qaIssuesStatus');receipts_path.write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
  continue
 body={'stringId':sid,'languageId':'sv-SE','text':text,'addToTm':False}
 if category is not None:body['pluralCategoryName']=category
 try:
  created=req('POST',f'/projects/{PID}/translations',body)
  if isinstance(created,list):
   if len(created)!=1:raise RuntimeError(f'unexpected create response for {sid}: {created!r}')
   created=created[0]
  if not isinstance(created,dict) or 'id' not in created:raise RuntimeError(f'missing translation ID for {sid}: {created!r}')
  tid=created['id'];status='created'
  rec={'projectId':PID,'fileId':FID,'component':'gitlab.pot','stringId':sid,'pluralCategoryName':category,'text':text,'translationId':tid,'changeType':'new' if sid in new_ids else 'correction-suggestion','postStatus':status,'directReadbackExact':False}
  receipts.append(rec);receipts_path.write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
 except RuntimeError as err:
  if str(err)!='DUPLICATE_TRANSLATION':raise
  found=req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100')
  rows=[x.get('data',x) for x in found] if isinstance(found,list) else found.get('data',[]) if isinstance(found,dict) else []
  match=next((x for x in rows if x.get('text')==text and x.get('pluralCategoryName')==category),None)
  if not match:raise RuntimeError(f'duplicate without an exact existing match for {sid}/{category}')
  tid=match['id'];status='existing-exact'
  time.sleep(.25)
 saved=req('GET',f'/projects/{PID}/translations/{tid}')
 if saved.get('text')!=text or saved.get('pluralCategoryName')!=category:
  raise RuntimeError(f'readback mismatch: {sid}/{category}; expected={text!r}; got={saved!r}')
 rec={'projectId':PID,'fileId':FID,'component':'gitlab.pot','stringId':sid,'pluralCategoryName':category,'text':text,'translationId':tid,'changeType':'new' if sid in new_ids else 'correction-suggestion','postStatus':status,'qaIssuesStatus':saved.get('qaIssuesStatus'),'isPreTranslated':saved.get('isPreTranslated'),'directReadbackExact':True}
 if not any((x['stringId'],x.get('pluralCategoryName'),x['text'])==key for x in receipts):receipts.append(rec)
 else:
  existing=next(x for x in receipts if (x['stringId'],x.get('pluralCategoryName'),x['text'])==key);existing['directReadbackExact']=True;existing['qaIssuesStatus']=saved.get('qaIssuesStatus')
 done.add(key);receipts_path.write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');time.sleep(.25)
 if i%50==0:print(f'verified {i}/{len(payload)} forms; new={sum(x["changeType"]=="new" for x in receipts)}, corrections={sum(x["changeType"]=="correction-suggestion" for x in receipts)}',flush=True)
# Refresh status only; do not download another full translation file today.
progress=req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=500');progress=[x.get('data',x) for x in progress] if isinstance(progress,list) else progress.get('data',[]);stat=next(x for x in progress if x['fileId']==FID)
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':'GitLab','projectId':PID,'component':'gitlab.pot','fileId':FID,'before':{'translated':37702,'total':37887,'untranslated':185,'wordsTranslated':285099,'wordsTotal':286800},'after':stat,'newStrings':185,'newForms':190,'correctionStrings':len({x['stringId'] for x in receipts if x['changeType']=='correction-suggestion'}),'correctionSuggestions':sum(x['changeType']=='correction-suggestion' for x in receipts),'formsSubmitted':len(receipts),'directReadbackExact':sum(bool(x['directReadbackExact']) for x in receipts),'qaPreupload':qa,'blockers':[]}
json.dump(report,open(D/'postupload-report.json','w'),ensure_ascii=False,indent=2);print('UPLOAD_DONE',json.dumps({'newStrings':185,'newForms':190,'correctionSuggestions':report['correctionSuggestions'],'readbacksExact':report['directReadbackExact'],'after':stat},ensure_ascii=False),flush=True)
