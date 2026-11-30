import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path(__file__).parent
IDS=[250132,250138,250140,250142,250144,250146,250148,250150,250152,250154,250158,250160,250162]
def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:600]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');pg=[x.get('data',x) for x in d.get('data',[])];out+=pg
  if len(pg)<100:return out
  off+=100
sources=[]
for sid in IDS:
 s=req(f'/projects/4/strings/{sid}')['data']
 if (s.get('branchId'),s.get('fileId'))!=(244,2371):raise SystemExit(f'wrong source scope {sid}')
 ts=rows(f'/projects/4/translations?languageId=sv&stringId={sid}')
 if ts:raise SystemExit(f'translation is no longer missing {sid}')
 sources.append({**s,'translations':ts});time.sleep(.15)
progress=next(x.get('data',x) for x in req('/projects/4/branches/244/languages/progress?limit=100').get('data',[]) if x.get('data',x).get('languageId')=='sv')
(B/'batch-123-current-source-and-translations.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2)+'\n')
(B/'batch-123-progress-before-review.json').write_text(json.dumps([progress],ensure_ascii=False,indent=2)+'\n')
(B/'batch-123-ids.json').write_text(json.dumps([{'id':x['id'],'fileId':x['fileId']} for x in sources],indent=2)+'\n')
print(json.dumps({'verifiedMissing':len(sources),'progress':progress['phrases'],'items':[{'id':x['id'],'identifier':x['identifier'],'source':x['text'],'context':x.get('context')} for x in sources]},ensure_ascii=False,indent=2),flush=True)
