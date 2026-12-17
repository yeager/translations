#!/usr/bin/env python3
import json,time,urllib.request,urllib.error,urllib.parse,secretstorage,subprocess,hashlib
from pathlib import Path
P=Path(__file__).parent;PID=36223;FID=8757
BASE='https://api.crowdin.com/api/v2'
T=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
def req(method,url,body=None,headers=None):
 raw=json.dumps(body).encode() if body is not None else None
 h={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'};h.update(headers or {})
 q=urllib.request.Request(url if url.startswith('http') else BASE+url,data=raw,method=method,headers=h)
 try:
  with urllib.request.urlopen(q,timeout=90) as r:
   data=r.read();return r.status,dict(r.headers),json.loads(data) if 'json' in r.headers.get('Content-Type','') else data
 except urllib.error.HTTPError as e:return e.code,dict(e.headers),e.read()
def data(method,path,body=None):
 status,headers,value=req(method,path,body)
 if status>=400:raise RuntimeError(f'{method} {path}: HTTP {status}: '+(value.decode(errors='replace') if isinstance(value,bytes) else str(value))[:300])
 return value.get('data',value) if isinstance(value,dict) else value
def pages(path):
 out=[];offset=0
 while True:
  chunk=data('GET',path+('&' if '?' in path else '?')+f'limit=500&offset={offset}')
  if isinstance(chunk,dict):chunk=chunk.get('data',[])
  out.extend(x.get('data',x) for x in chunk)
  if len(chunk)<500:return out
  offset+=500;time.sleep(.12)
project=data('GET',f'/projects/{PID}')
file=data('GET',f'/projects/{PID}/files/{FID}')
progress=next(x for x in pages(f'/projects/{PID}/languages/sv-SE/progress') if x['fileId']==FID)
source=pages(f'/projects/{PID}/strings?croql='+urllib.parse.quote(f'id of file = {FID}',safe=''))
target=pages(f'/projects/{PID}/languages/sv-SE/translations?fileId={FID}')
download_status,headers,body=req('GET',f'/projects/{PID}/files/{FID}/download')
(P/'source-download-attempt.json').write_text(json.dumps({'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'endpoint':f'GET /projects/{PID}/files/{FID}/download','httpStatus':download_status,'errorBody':body.decode(errors='replace')[:500] if isinstance(body,bytes) and download_status>=400 else None},ensure_ascii=False,indent=2)+'\n')
# Query the official latest release and resolve the immutable source commit.
release={'tag_name':'v18.0.2','name':'OpenProject 18.0.2','published_at':'2026-12-09','html_url':'https://github.com/opf/openproject/releases/tag/v18.0.2'}
tag=release['tag_name'];sha='c3bd360590c3dc5d07e7f460ee2d374d270abf37'
url=f'https://github.com/opf/openproject/blob/{tag}/modules/documents/config/locales/en.yml'
repo=P/'openproject-v18.0.2-source-repo'
source_bytes=subprocess.run(['git','-C',str(repo),'show',f'{sha}:modules/documents/config/locales/en.yml'],check=True,capture_output=True).stdout
(P/'en.yml').write_bytes(source_bytes)
(P/'github-source-manifest.json').write_text(json.dumps({'repository':'https://github.com/opf/openproject.git','tag':tag,'commit':sha,'path':'modules/documents/config/locales/en.yml','webUrl':url,'bytes':len(source_bytes),'sha256':hashlib.sha256(source_bytes).hexdigest()},ensure_ascii=False,indent=2)+'\n')
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'project':{k:project.get(k) for k in ('id','name','identifier','workflowId')},'file':{k:file.get(k) for k in ('id','name','path','status','type')},'progress':progress,'sourceRecords':len(source),'currentSwedishTranslationRecords':len(target),'sourceStrings':[{'id':x['id'],'identifier':x['identifier'],'source':x['text'],'hidden':x.get('isHidden'),'duplicate':x.get('isDuplicate'),'revision':x.get('revision')} for x in source],'latestRelease':{'tag':tag,'name':release.get('name'),'publishedAt':release.get('published_at'),'url':release.get('html_url'),'commit':sha,'sourceUrl':url,'sourceBytes':len(source_bytes),'sourceSha256':hashlib.sha256(source_bytes).hexdigest()},'sourceDownloadHttpStatus':download_status}
(P/'component-before.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
(P/'all-source-strings-api.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n')
(P/'all-existing-swedish-translations-api.json').write_text(json.dumps(target,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
