#!/usr/bin/env python3
"""Submit only the verified 41 missing GitLab translations, read back each form."""
import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=288872;FID=16
payload=json.loads((P/'upload-payload.json').read_text())
pre=json.loads((P/'preupload-live-state.json').read_text())
assert pre['all41StillUntranslated'] and pre['exactSourcesCurrent'] and pre['file']['status']=='active' and pre['project']['workflowId'] is None
assert pre['crowdinQa']['formsChecked']==len(payload)==43 and pre['crowdinQa']['issueCount']==0
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
BASE='https://api.crowdin.com/api/v2'
def req(method,path,body=None):
    raw=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
    for n in range(8):
        q=urllib.request.Request(BASE+path,data=raw,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(q,timeout=60) as r:
                obj=json.load(r);return obj.get('data',obj)
        except urllib.error.HTTPError as e:
            if e.code==429 or e.code>=500:
                time.sleep(max(float(e.headers.get('Retry-After','1')),min(30,2**n)));continue
            raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
    raise RuntimeError('retry limit '+method+' '+path)
revisions={int(x['stringId']):x['revision'] for x in pre['sourceRevisions']}
by_string={}
for x in payload:by_string.setdefault(int(x['stringId']),[]).append(x)
receipts=[]
if (P/'upload-receipts.json').exists() and (P/'upload-receipts.json').stat().st_size:
    raise SystemExit('Upload receipts already exist; do not repost. Run finalize_gitlab_status.py.')
for n,(sid,forms) in enumerate(by_string.items(),1):
    source=req('GET',f'/projects/{PID}/strings/{sid}')
    assert source.get('fileId')==FID and source.get('revision')==revisions[sid] and not source.get('isHidden') and not source.get('isDuplicate'),f'source changed for {sid}'
    assert not req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100'),f'translation appeared for {sid}'
    for form in forms:
        created=req('POST',f'/projects/{PID}/translations',form)
        if isinstance(created,list):
            assert len(created)==1,(sid,form.get('pluralCategoryName'),created)
            created=created[0]
        translation_id=created['id']
        time.sleep(.25)
        saved=req('GET',f'/projects/{PID}/translations/{translation_id}')
        assert saved.get('text')==form['text'],f'readback mismatch: {sid}/{form.get("pluralCategoryName","other")}'
        receipt={'projectId':PID,'fileId':FID,'file':'gitlab.pot','stringId':sid,'pluralCategoryName':form.get('pluralCategoryName'),'text':form['text'],'translationId':translation_id,'qaIssuesStatus':saved.get('qaIssuesStatus'),'status':'uploaded-and-direct-readback-equal'}
        receipts.append(receipt)
        (P/'upload-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
        time.sleep(.25)
    if n%10==0:print(f'verified {n}/{len(by_string)} strings; {len(receipts)} forms',flush=True)
progress=[x for x in req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=500') if x.get('data',x).get('fileId')==FID]
stat=(progress[0].get('data',progress[0]))
query='id of file = 16 and count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
missing=req('GET',f'/projects/{PID}/strings?croql='+__import__('urllib.parse').parse.quote(query,safe='')+'&limit=500')
remaining=len(missing)
assert len(receipts)==43 and stat['phrases']['translated']==37782 and stat['phrases']['total']==37782 and remaining==0,{'forms':len(receipts),'progress':stat,'remaining':remaining}
report={'checkedAt':'2026-12-17','project':'GitLab','projectId':PID,'file':'gitlab.pot','fileId':FID,'before':{'translated':37741,'total':37782,'missing':41},'after':stat,'stringsSubmitted':len(by_string),'translationFormsSubmitted':len(receipts),'directReadbacksExact':sum(x['status']=='uploaded-and-direct-readback-equal' for x in receipts)==43,'missingVisibleAfter':remaining,'qaBeforeUpload':pre['crowdinQa'],'blockers':['Crowdin native source download and translation build both returned HTTP 403; browser generated a complete export but browser policy blocked accessing its downloads page, and the export did not appear in Hämtningar. The 41-row missing-source snapshot is archived; full source/target catalogs are not available locally.']}
(P/'postupload-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'uploadedStrings':len(by_string),'uploadedForms':len(receipts),'exactReadbacks':report['directReadbacksExact'],'translated':stat['phrases']['translated'],'total':stat['phrases']['total'],'remaining':remaining,'translationProgress':stat['translationProgress']},ensure_ascii=False,indent=2))
