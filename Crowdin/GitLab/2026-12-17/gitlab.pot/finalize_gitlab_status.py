#!/usr/bin/env python3
"""Verify all GitLab upload receipts and record the component's final status."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=288872;FID=16
receipts=json.loads((P/'upload-receipts.json').read_text())
expected=json.loads((P/'upload-payload.json').read_text())
assert len(receipts)==len(expected)==43
assert {(x['stringId'],x.get('pluralCategoryName'),x['text']) for x in receipts}=={(x['stringId'],x.get('pluralCategoryName'),x['text']) for x in expected}
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
BASE='https://api.crowdin.com/api/v2'
def req(method,path):
    for n in range(8):
        q=urllib.request.Request(BASE+path,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
        try:
            with urllib.request.urlopen(q,timeout=60) as r:
                obj=json.load(r);return obj.get('data',obj)
        except urllib.error.HTTPError as e:
            if e.code==429 or e.code>=500:
                time.sleep(max(float(e.headers.get('Retry-After','1')),min(30,2**n)));continue
            raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
    raise RuntimeError('retry limit '+method+' '+path)
for x in receipts:
    saved=req('GET',f'/projects/{PID}/translations/{x["translationId"]}')
    assert saved.get('text')==x['text'],f'readback changed: {x["stringId"]}/{x.get("pluralCategoryName")}'
progress=req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=500')
stat=next(x.get('data',x) for x in progress if x.get('data',x).get('fileId')==FID)
query='id of file = 16 and count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
missing=req('GET',f'/projects/{PID}/strings?croql='+urllib.parse.quote(query,safe='')+'&limit=500')
remaining=len(missing.get('data',[])) if isinstance(missing,dict) else len(missing)
assert stat['phrases']['translated']==stat['phrases']['total']==37782 and remaining==0
report={'checkedAt':'2026-12-17','project':'GitLab','projectId':PID,'file':'gitlab.pot','fileId':FID,'before':{'translated':37741,'total':37782,'missing':41},'after':stat,'stringsSubmitted':41,'translationFormsSubmitted':43,'allPostUploadReadbacksStillExact':True,'missingVisibleAfter':remaining,'qaBeforeUpload':{'formsChecked':43,'issuesCount':0},'blockers':['Crowdin native source download and translation build both returned HTTP 403. The browser generated a complete export, but browser policy blocked its downloads page and the file did not appear in Hämtningar. The complete target/source catalogs are therefore not archived; all 41 missing source entries and their direct upload receipts are archived.']}
(P/'postupload-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':'GitLab','file':'gitlab.pot','before':report['before'],'after':{'translated':stat['phrases']['translated'],'total':stat['phrases']['total'],'translationProgress':stat['translationProgress']},'stringsSubmitted':41,'formsSubmitted':43,'allReadbacksExact':True,'missingVisibleAfter':remaining,'blockers':report['blockers']},ensure_ascii=False,indent=2))
