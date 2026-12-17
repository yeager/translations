#!/usr/bin/env python3
"""Submit one validated new translation plus one validated correction; verify each against live Crowdin."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223;FID=7641;NEW_SID=1524257;CORR_SID=1433462;OLD_TID=6183815
BASE='https://api.crowdin.com/api/v2'
pre=json.loads((P/'preupload-live-state.json').read_text())
qa=json.loads((P/'qa-changed-results.json').read_text())
new_form=json.loads((P/'reviewed-translations.json').read_text())[0]
correction=json.loads((P/'reviewed-corrections.json').read_text())[0]
assert pre['ready'] and pre['newString']['currentlyMissing'] and pre['correctionTarget']['approvalRecords']==[]
assert qa==[],qa
assert new_form['translation']=='Format för visning av valutavärden. %n ersätts med valutavärdet och %u med valutaenheten.'
assert correction['translation']=='Budgetens totalsummor' and correction['oldTranslationId']==OLD_TID
assert (P/'upload-receipts.json').exists() is False, 'Receipts exist; inspect before retrying'
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
def req(method,path,body=None,allow404=False):
 raw=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(8):
  q=urllib.request.Request(BASE+path,data=raw,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:
    data=r.read();return json.loads(data) if data else None
  except urllib.error.HTTPError as e:
   if allow404 and e.code==404:return {'httpStatus':404}
   if e.code==429 or e.code>=500:
    time.sleep(max(float(e.headers.get('Retry-After','1')),min(30,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
 raise RuntimeError(f'retry limit {method} {path}')
def unbox(x):return x.get('data',x) if isinstance(x,dict) else x
receipts=[]
# Add the new translation first.
created=unbox(req('POST',f'/projects/{PID}/translations',{'stringId':NEW_SID,'languageId':'sv-SE','text':new_form['translation'],'addToTm':False}))
new_tid=created.get('id') or created.get('translationId')
assert new_tid,created
time.sleep(.5)
saved=unbox(req('GET',f'/projects/{PID}/translations/{new_tid}'))
assert saved.get('text')==new_form['translation'],saved
receipts.append({'operation':'add','stringId':NEW_SID,'translationId':new_tid,'text':saved['text'],'qaIssuesStatus':saved.get('qaIssuesStatus'),'exactReadback':True})
(P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
time.sleep(.5)
# Add replacement, verify it, then remove the known unapproved and QA-failed old record.
added=unbox(req('POST',f'/projects/{PID}/translations',{'stringId':CORR_SID,'languageId':'sv-SE','text':correction['translation'],'addToTm':False}))
new_corr_tid=added.get('id') or added.get('translationId')
assert new_corr_tid,added
time.sleep(.5)
saved_corr=unbox(req('GET',f'/projects/{PID}/translations/{new_corr_tid}'))
assert saved_corr.get('text')==correction['translation'],saved_corr
receipts.append({'operation':'add-replacement','stringId':CORR_SID,'translationId':new_corr_tid,'text':saved_corr['text'],'qaIssuesStatus':saved_corr.get('qaIssuesStatus'),'exactReadback':True})
(P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
time.sleep(.5)
# Crowdin documents translation batch operations as remove/add only; delete only after replacement readback passed.
removed=req('PATCH',f'/projects/{PID}/translations',[{'op':'remove','path':f'/{OLD_TID}'}])
time.sleep(.5)
correction_rows=req('GET',f'/projects/{PID}/languages/sv-SE/translations?fileId={FID}&limit=500').get('data',[])
correction_rows=[unbox(x) for x in correction_rows]
new_rows=[x for x in correction_rows if x.get('stringId')==NEW_SID]
corrected_rows=[x for x in correction_rows if x.get('stringId')==CORR_SID]
assert len(new_rows)==1 and new_rows[0].get('translationId')==new_tid and new_rows[0].get('text')==new_form['translation'],new_rows
assert len(corrected_rows)==1 and corrected_rows[0].get('translationId')==new_corr_tid and corrected_rows[0].get('text')==correction['translation'],corrected_rows
receipts.append({'operation':'remove-old-correction','translationId':OLD_TID,'result':removed,'oldRecordAbsent':True,'exactCurrentTargetReadback':True})
(P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
progress_rows=req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=500').get('data',[])
progress_rows=[unbox(x) for x in progress_rows]
progress=next(x for x in progress_rows if x.get('fileId')==FID)
assert progress['phrases']['translated']==progress['phrases']['total'],progress
assert progress['words']['translated']==progress['words']['total'],progress
post={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'projectId':PID,'workflowId':pre['workflowId'],'fileId':FID,'filePath':pre['file']['path'],'before':pre['progress'],'after':progress,'newStrings':1,'correctedExistingStrings':1,'exactDirectReadbacks':True,'remainingMissingStrings':progress['phrases']['total']-progress['phrases']['translated'],'crowdinQaIssuesForChangedForms':qa,'blockers':['Crowdin native file download and language build returned HTTP 403; the complete English source was fetched once from the official OpenProject GitHub dev branch, while the full Swedish catalog snapshot was reconstructed from Crowdin API records.']}
(P/'postupload-report.json').write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'newTranslationId':new_tid,'correctionTranslationId':new_corr_tid,'removedOldTranslationId':OLD_TID,'exactReadbacks':True,'newStringQa':saved.get('qaIssuesStatus'),'correctionQa':saved_corr.get('qaIssuesStatus'),'progress':progress,'remaining':post['remainingMissingStrings']},ensure_ascii=False,indent=2))
