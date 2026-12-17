#!/usr/bin/env python3
"""Read current Vikunja project/file/progress and capture today's full-source attempt."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=462614
P.mkdir(parents=True,exist_ok=True)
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
files=pages(f'/projects/{PID}/files?')
progress=pages(f'/projects/{PID}/languages/sv-SE/progress?')
allstat={str(x['fileId']):x for x in progress}
query='count of languages summary where (language = @language:"sv-SE" and is translated) = 0 and not is hidden and not is duplicate'
missing=pages(f'/projects/{PID}/strings?croql='+urllib.parse.quote(query,safe=''))
missing=[x for x in missing if any(x['fileId']==f['id'] for f in files)]
fileids={f['id'] for f in files}
missing=[x for x in missing if x['fileId'] in fileids]
assert len(files)==3,(len(files),files)
(P/'project-before-component.json').write_text(json.dumps({'checkedAt':'2026-12-17','project':{k:project.get(k) for k in ('id','name','identifier','sourceLanguageId','targetLanguageIds','workflowId')},'files':files,'progress':[allstat.get(str(f['id'])) for f in files],'missingStrings':missing},ensure_ascii=False,indent=2)+'\n')
# One daily complete-file download attempt per source file.
download=[]
for f in files:
    entry={'attemptedAt':'2026-12-17','fileId':f['id'],'file':f['name'],'endpoint':f'GET /projects/{PID}/files/{f["id"]}/download'}
    try:
        q=urllib.request.Request(BASE+f'/projects/{PID}/files/{f["id"]}/download',headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
        with urllib.request.urlopen(q,timeout=90) as r:
            data=json.load(r); url=data['data']['url'];entry['http']=r.status
        q=urllib.request.Request(url,headers={'Accept':'application/octet-stream'})
        with urllib.request.urlopen(q,timeout=90) as r:
            raw=r.read();ctype=r.headers.get('Content-Type','application/octet-stream')
            name=f['name'];(P/name).write_bytes(raw);entry.update({'contentType':ctype,'savedAs':name,'bytes':len(raw)})
    except urllib.error.HTTPError as e:
        body=e.read();entry.update({'http':e.code,'body':body.decode(errors='replace')[:1000]})
    download.append(entry);time.sleep(.4)
(P/'source-download-attempt.json').write_text(json.dumps(download,ensure_ascii=False,indent=2)+'\n')
build={'requestedAt':'2026-12-17','request':{'targetLanguageIds':['sv-SE'],'skipUntranslatedStrings':False,'skipUntranslatedFiles':False,'exportApprovedOnly':False}}
try:
    build['response']=req('POST',f'/projects/{PID}/translations/builds',build['request'])
except RuntimeError as e:build['error']=str(e)
(P/'translation-build-attempt.json').write_text(json.dumps(build,ensure_ascii=False,indent=2)+'\n')
release={'checkedAt':'2026-12-17','latestStable':'2.8.0','releasedAt':'2026-11-05','officialRelease':'https://github.com/go-vikunja/vikunja/releases/tag/v2.8.0','officialChangelog':'https://vikunja.io/changelog/vikunja-2.8.0-was-released/'}
(P/'release-check.json').write_text(json.dumps(release,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':{k:project.get(k) for k in ('id','name','identifier','workflowId')},'files':[{k:f.get(k) for k in ('id','name','path','status','type')} for f in files],'progress':[allstat.get(str(f['id'])) for f in files],'missing':len(missing),'sourceDownload':download,'buildKeys':list(build),'release':release},ensure_ascii=False,indent=2))
