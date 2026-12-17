import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'batch-31123-reviewed.json'));pid=31;fid=31123
secret=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin');base='https://api.crowdin.com/api/v2'
def req(method,path,body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None
 for n in range(8):
  q=urllib.request.Request(base+path,data=data,method=method,headers={'Authorization':'Bearer '+secret,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r).get('data',[])
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(30,2**n)));continue
   raise RuntimeError(f'{method} {path}: HTTP {e.code}: '+e.read().decode(errors='replace')[:300])
 raise RuntimeError('retry limit '+method+' '+path)
proj=req('GET',f'/projects/{pid}');files=[x.get('data',x) for x in req('GET',f'/projects/{pid}/files?limit=500')];file=next(x for x in files if x['id']==fid);pr=[x.get('data',x) for x in req('GET',f'/projects/{pid}/languages/sv-SE/progress?limit=500')];stats={str(x['fileId']):x for x in pr}
(p/'component-list-before.json').write_text(json.dumps({'project':proj,'files':files,'checkedAt':'2026-12-17'},ensure_ascii=False,indent=2)+'\n');(p/'swedish-stats-before.json').write_text(json.dumps({'language':'sv-SE','statsByFile':stats,'checkedAt':'2026-12-17'},ensure_ascii=False,indent=2)+'\n')
checks=[]
for x in rows:
 live=req('GET',f'/projects/{pid}/strings/{x["stringId"]}')
 if live.get('text')!=x['source'] or live.get('revision')!=x['revision'] or live.get('fileId')!=fid or live.get('isHidden') or live.get('isDuplicate'):raise RuntimeError('source changed or inactive '+str(x['stringId']))
 existing=req('GET',f'/projects/{pid}/translations?stringId={x["stringId"]}&languageId=sv-SE&limit=100')
 if existing:raise RuntimeError('translation already exists '+str(x['stringId']))
 checks.append(x['stringId']);time.sleep(.12)
report={'checkedAt':'2026-12-17','project':proj['name'],'projectId':pid,'fileId':fid,'file':file['name'],'path':file['path'],'fileStatus':file['status'],'workflowId':proj.get('workflowId'),'before':stats[str(fid)],'allSourcesCurrent':True,'allStringsStillUntranslated':True,'checkedStringIds':checks,'sourceRevisions':sorted({x['revision'] for x in rows}),'nativeSourceDownload':'HTTP 403; full source list stored from paginated API'}
(p/'preflight-live.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
qa=req('POST',f'/projects/{pid}/translations/validate-qa-checks',[{'stringId':x['stringId'],'languageId':'sv-SE','text':x['translation']} for x in rows]);issues=[x.get('data',x) for x in qa if x.get('data',x)] if isinstance(qa,list) else []
summary={'issuesCount':len(issues),'categories':{c:sum(1 for x in issues if x.get('category')==c) for c in sorted({x.get('category') for x in issues})},'issues':issues}
(p/'crowdin-qa-preupload.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'project':proj['name'],'file':file['name'],'fileStatus':file['status'],'workflowId':proj.get('workflowId'),'stats':stats[str(fid)],'preflight':True,'qa':{k:v for k,v in summary.items() if k!='issues'}},ensure_ascii=False,indent=2))
