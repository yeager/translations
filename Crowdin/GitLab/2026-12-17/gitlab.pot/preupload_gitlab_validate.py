#!/usr/bin/env python3
"""Recheck GitLab project/file/source state and Crowdin QA before upload."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=288872;FID=16
snapshot=json.loads((P/'component-preflight-and-missing.json').read_text())
payload=json.loads((P/'upload-payload.json').read_text())
sources={x['id']:x for x in snapshot['missingStrings']}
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
    result=[];offset=0
    while True:
        sep='&' if '?' in path else '?';data=req('GET',path+sep+f'limit=500&offset={offset}')['data']
        result.extend(x['data'] for x in data)
        if len(data)<500:return result
        offset+=500;time.sleep(.12)
project=req('GET',f'/projects/{PID}')['data']
file=req('GET',f'/projects/{PID}/files/{FID}')['data']
progress=[x for x in pages(f'/projects/{PID}/languages/sv-SE/progress?') if x['fileId']==FID][0]
query=f'id of file = {FID} and count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
missing=pages(f'/projects/{PID}/strings?croql='+urllib.parse.quote(query,safe=''))
assert len(missing)==41 and {x['id'] for x in missing}==set(sources),len(missing)
checked=[]
for sid,old in sources.items():
    live=req('GET',f'/projects/{PID}/strings/{sid}')['data']
    assert live.get('text')==old['text'] and live.get('revision')==old['revision'] and live.get('fileId')==FID and not live.get('isHidden') and not live.get('isDuplicate'),f'source changed or inactive: {sid}'
    translations=req('GET',f'/projects/{PID}/translations?stringId={sid}&languageId=sv-SE&limit=100').get('data',[])
    assert not translations,f'target translation appeared since source snapshot: {sid}'
    checked.append({'stringId':sid,'revision':live['revision'],'stillUntranslated':True})
    time.sleep(.12)
qa=req('POST',f'/projects/{PID}/translations/validate-qa-checks',payload)
(P/'crowdin-qa-preupload.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
qa_rows=qa.get('data',[]) if isinstance(qa,dict) else qa
issues=[]
for row in qa_rows:
    val=row.get('data',row) if isinstance(row,dict) else row
    if val:issues.append(val)
pre={'checkedAt':'2026-12-17','project':{k:project.get(k) for k in ('id','name','identifier','sourceLanguageId','targetLanguageIds','workflowId')},'file':{k:file.get(k) for k in ('id','name','path','status','type')},'progress':progress,'all41StillUntranslated':True,'exactSourcesCurrent':True,'sourceRevisions':checked,'crowdinQa':{'formsChecked':len(payload),'issueCount':len(issues),'issues':issues}}
(P/'preupload-live-state.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':pre['project'],'file':pre['file'],'progress':progress,'stringIdsStillUntranslated':len(checked),'qa':pre['crowdinQa']},ensure_ascii=False,indent=2))
