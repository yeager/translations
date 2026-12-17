#!/usr/bin/env python3
"""Upload only 28 verified Vikunja strings and verify exact Crowdin readback."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=462614;FID=4
pre=json.loads((P/'preupload-live-state.json').read_text())
payload=json.loads((P/'upload-payload.json').read_text())
snapshot=json.loads((P/'project-before-component.json').read_text())
assert pre['all28StillUntranslated'] and pre['exactSourcesCurrent'] and pre['file']['status']=='active' and pre['project']['workflowId'] is None
assert pre['crowdinQa']['formsChecked']==len(payload)==28 and pre['crowdinQa']['unresolvedIssues']==[]
assert len(pre['crowdinQa']['ignoredDocumentedSpellingExceptions'])==6
source_rows={x['id']:x for x in snapshot['missingStrings']}
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
BASE='https://api.crowdin.com/api/v2'
def req(method,path,body=None):
 raw=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(8):
  q=urllib.request.Request(BASE+path,data=raw,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:
    time.sleep(max(float(e.headers.get('Retry-After','1')),min(30,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
 raise RuntimeError('retry limit '+method+' '+path)
def pages(path):
 out=[];offset=0
 while True:
  sep='&' if '?' in path else '?';xs=req('GET',path+sep+f'limit=500&offset={offset}')['data']
  out.extend(x['data'] for x in xs)
  if len(xs)<500:return out
  offset+=500;time.sleep(.12)
def pr(plural=False):
 q='id of file = 4 and count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
 return pages(f'/projects/{PID}/strings?croql='+urllib.parse.quote(q,safe=''))
receipts=[]
if (P/'upload-receipts.json').exists() and (P/'upload-receipts.json').stat().st_size:
 raise SystemExit('Existing receipts found; inspect them and do not repost translations.')
for n,form in enumerate(payload,1):
 sid=form['stringId'];old=source_rows[sid]
 live=req('GET',f'/projects/{PID}/strings/{sid}')['data']
 assert live.get('text')==old['text'] and live.get('revision')==old['revision'] and live.get('fileId')==FID,f'source changed for {sid}'
 assert not req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100').get('data',[]),f'target appeared for {sid}'
 created=req('POST',f'/projects/{PID}/translations',form)
 if isinstance(created,dict):created=created.get('data',created)
 if isinstance(created,list):
  assert len(created)==1,(sid,created);created=created[0]
 if isinstance(created,dict) and 'data' in created and isinstance(created['data'],dict):created=created['data']
 tid=created['id'];time.sleep(.3)
 saved=req('GET',f'/projects/{PID}/translations/{tid}')
 if isinstance(saved,dict):saved=saved.get('data',saved)
 assert saved.get('text')==form['text'],f'readback mismatch: {sid}'
 receipt={'projectId':PID,'fileId':FID,'file':'en.json','stringId':sid,'identifier':old['identifier'],'text':form['text'],'translationId':tid,'qaIssuesStatus':saved.get('qaIssuesStatus'),'status':'uploaded-and-direct-readback-equal'}
 receipts.append(receipt);(P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
 time.sleep(.35)
 if n%5==0:print(f'verified {n}/{len(payload)}',flush=True)
project=req('GET',f'/projects/{PID}')['data']
files=pages(f'/projects/{PID}/files?')
progress=pages(f'/projects/{PID}/languages/sv-SE/progress?')
stat={str(x['fileId']):x for x in progress}
remaining=pr()
assert len(receipts)==28 and len(remaining)==0,(len(receipts),len(remaining))
assert stat[str(FID)]['phrases']['translated']==stat[str(FID)]['phrases']['total'],stat[str(FID)]
report={'checkedAt':'2026-12-17','project':'Vikunja','projectId':PID,'workflowId':project.get('workflowId'),'componentFile':'en.json','fileId':FID,'before':pre['progress'],'after':stat[str(FID)],'allFilesAfter':[stat.get(str(f['id'])) for f in files],'newStrings':28,'correctedExistingStrings':0,'submittedForms':len(receipts),'directReadbacksExact':True,'missingVisibleAfter':len(remaining),'crowdinQaBeforeUpload':pre['crowdinQa'],'blockers':['Crowdin native source download and translations build return HTTP 403; complete English and Swedish frontend catalogues were downloaded from upstream GitHub main for local context. GitHub sv-SE snapshot has 996 entries, while live Crowdin has 1,641 translated phrases.','Crowdin QA flagged 6 spellcheck items only for established webhook forms (webhooks, webhookar, webhooken); Hunspell passes using documented term exceptions.']}
(P/'postupload-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploadedStrings':len(receipts),'exactReadbacks':report['directReadbacksExact'],'translated':stat[str(FID)]['phrases']['translated'],'total':stat[str(FID)]['phrases']['total'],'translationProgress':stat[str(FID)]['translationProgress'],'remaining':len(remaining),'fileStats':report['allFilesAfter']},ensure_ascii=False,indent=2))
