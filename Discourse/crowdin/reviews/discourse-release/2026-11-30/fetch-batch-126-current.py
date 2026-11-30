import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path(__file__).parent;H={'Authorization':'Bearer '+T,'Accept':'application/json'}
def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers=H)
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:500]}')
 raise RuntimeError('retry limit '+path)
def rows(path):
 out=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');pg=[x.get('data',x) for x in d.get('data',[])];out+=pg
  if len(pg)<100:return out
  off+=100
idx=json.load(open(B/'batch-124-recent-source-index.json'))['strings']
known={x['stringId'] for x in json.load(open('Discourse/crowdin/original/translations/release-244-sv-current-20261130-latest.json'))}
for p in B.glob('batch-*-proposed.json'):
 try:known.update(int(x['stringId']) for x in json.load(open(p)) if isinstance(x,dict) and 'stringId' in x)
 except Exception:pass
cands=[s for s in sorted(idx,key=lambda x:x['id']) if s['id'] not in known and not s.get('isHidden') and not s.get('isDuplicate')]
selected=[];checked=[]
for cached in cands:
 if len(selected)>=32:break
 s=req(f"/projects/4/strings/{cached['id']}")['data']
 if (s.get('branchId'),s.get('fileId'))!=(244,2371):continue
 ts=rows(f"/projects/4/translations?languageId=sv&stringId={s['id']}")
 checked.append({'id':s['id'],'hasTranslations':bool(ts)})
 if ts:continue
 selected.append({**s,'translations':ts});time.sleep(.12)
if len(selected)<32:raise SystemExit(f'only {len(selected)} confirmed missing strings found in indexed pages')
progress=next(x.get('data',x) for x in req('/projects/4/branches/244/languages/progress?limit=100').get('data',[]) if x.get('data',x).get('languageId')=='sv')
(B/'batch-126-current-source-and-translations.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
(B/'batch-126-progress-before-review.json').write_text(json.dumps([progress],ensure_ascii=False,indent=2)+'\n')
(B/'batch-126-ids.json').write_text(json.dumps([{'id':x['id'],'fileId':x['fileId']} for x in selected],indent=2)+'\n')
(B/'batch-126-live-candidate-checks.json').write_text(json.dumps(checked,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'candidateChecks':checked,'selectedCount':len(selected),'progress':progress['phrases'],'items':[{'id':x['id'],'identifier':x['identifier'],'source':x['text'],'context':x.get('context')} for x in selected]},ensure_ascii=False,indent=2),flush=True)
