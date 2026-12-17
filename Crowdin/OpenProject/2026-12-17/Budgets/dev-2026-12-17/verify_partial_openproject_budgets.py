#!/usr/bin/env python3
import json,time,urllib.request,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223;FID=7641
receipts=json.loads((P/'upload-receipts.json').read_text());assert len(receipts)==2
ids={x['stringId']:x for x in receipts}
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
def get(path):
 q=urllib.request.Request('https://api.crowdin.com/api/v2'+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
def unbox(x):return x.get('data',x) if isinstance(x,dict) else x
active=[unbox(x) for x in get(f'/projects/{PID}/languages/sv-SE/translations?fileId={FID}&limit=500').get('data',[])]
history={}
for sid in ids:
 hist=[unbox(x) for x in get(f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100').get('data',[])]
 history[sid]=hist
 current=[x for x in active if x.get('stringId')==sid]
 assert len(current)==1 and current[0].get('translationId')==ids[sid]['translationId'] and current[0].get('text')==ids[sid]['text'],current
 saved=unbox(get(f'/projects/{PID}/translations/{ids[sid]["translationId"]}'))
 assert saved.get('text')==ids[sid]['text'],saved
 if sid==1433462:
  assert len(hist)==2 and any(x['text']=='Budgettotaler' for x in hist) and any(x['text']=='Budgetens totalsummor' for x in hist),hist
 else:assert len(hist)==1,hist
approvals=get(f'/projects/{PID}/approvals?stringId=1433462&languageId=sv-SE&limit=100').get('data',[])
progresses=[unbox(x) for x in get(f'/projects/{PID}/languages/sv-SE/progress?limit=500').get('data',[])]
progress=next(x for x in progresses if x.get('fileId')==FID)
assert progress['phrases']['translated']==progress['phrases']['total'] and progress['words']['translated']==progress['words']['total'],progress
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':'OpenProject','projectId':PID,'workflowId':None,'fileId':FID,'filePath':'/dev/budgets/config/locales/en.yml','before':json.loads((P/'preupload-live-state.json').read_text())['progress'],'after':progress,'newStrings':1,'correctedExistingStrings':1,'effectiveTranslationNow':'Budgetens totalsummor','activeTranslationReadback':{str(k):{'count':1,'translationId':ids[k]['translationId'],'text':ids[k]['text']} for k in ids},'correctionCandidatesInHistory':[{'translationId':x['id'],'text':x['text']} for x in history[1433462]],'approvalRecords':approvals,'exactReadbacksVerified':True,'remainingMissingStrings':0,'blockers':['The original unapproved translation "Budgettotaler" remains as an alternate translation record. Crowdin rejected removing it with permissionDenied because it was submitted by another user. The active language translation is the QA-passed replacement "Budgetens totalsummor".'], 'downloadLimitation':'Crowdin native source download and language build return HTTP 403. The complete English source was fetched once from the official OpenProject GitHub dev branch; the complete Swedish file is reconstructed from all Crowdin API translation records and clearly labeled as such.'}
(P/'postupload-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
