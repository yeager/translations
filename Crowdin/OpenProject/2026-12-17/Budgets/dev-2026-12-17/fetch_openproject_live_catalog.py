#!/usr/bin/env python3
"""Capture the complete Crowdin source/Swedish records and current GitHub source."""
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223;FID=7641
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
 raise RuntimeError('retry limit '+path)
def pages(path):
 out=[];offset=0
 while True:
  sep='&' if '?' in path else '?';xs=req('GET',path+sep+f'limit=500&offset={offset}')['data']
  out.extend(x.get('data',x) for x in xs)
  if len(xs)<500:return out
  offset+=500;time.sleep(.12)
project=req('GET',f'/projects/{PID}')['data'];file=req('GET',f'/projects/{PID}/files/{FID}')['data']
src=pages(f'/projects/{PID}/strings?croql='+urllib.parse.quote(f'id of file = {FID}',safe=''))
translations=pages(f'/projects/{PID}/languages/sv-SE/translations?fileId={FID}')
progress=[x.get('data',x) for x in req('GET',f'/projects/{PID}/languages/sv-SE/progress?limit=500')['data'] if x.get('data',x)['fileId']==FID][0]
(P/'all-source-strings-api.json').write_text(json.dumps(src,ensure_ascii=False,indent=2)+'\n')
(P/'all-existing-swedish-translations-api.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
(P/'live-catalog-manifest.json').write_text(json.dumps({'project':{k:project.get(k) for k in ('id','name','identifier','workflowId')},'file':{k:file.get(k) for k in ('id','name','path','status','type')},'progress':progress,'sourceRecords':len(src),'translationRecords':len(translations),'capturedAt':'2026-12-17'},ensure_ascii=False,indent=2)+'\n')
branch=urllib.request.Request('https://api.github.com/repos/opf/openproject/branches/dev',headers={'Accept':'application/vnd.github+json','User-Agent':'l10n-review'})
branch_data=json.load(urllib.request.urlopen(branch,timeout=60));sha=branch_data['commit']['sha']
url=f'https://raw.githubusercontent.com/opf/openproject/{sha}/modules/budgets/config/locales/en.yml'
q=urllib.request.Request(url,headers={'Accept':'text/plain','User-Agent':'l10n-review'})
with urllib.request.urlopen(q,timeout=90) as r:
 raw=r.read();P.joinpath('en.yml').write_bytes(raw);source_meta={'url':url,'sha':sha,'bytes':len(raw),'contentType':r.headers.get('Content-Type')}
(P/'github-source-manifest.json').write_text(json.dumps(source_meta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':project['name'],'file':file['path'],'sourceRecords':len(src),'translationsFromCrowdinApi':len(translations),'progress':progress,'githubSource':source_meta,'sampleTarget':translations[0] if translations else None},ensure_ascii=False,indent=2))
