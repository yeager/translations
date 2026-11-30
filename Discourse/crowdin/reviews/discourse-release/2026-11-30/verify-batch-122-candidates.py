import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];H={'Authorization':'Bearer '+T,'Accept':'application/json'};B=Path(__file__).parent
src=[x for x in json.load(open(B/'batch-122-live-branch-strings.json')) if x.get('fileId')==2371]
known={x['stringId'] for x in json.load(open('Discourse/crowdin/original/translations/release-244-sv-current-20261130-latest.json'))}
for p in B.glob('batch-*-proposed.json'):
 try:known.update(int(x['stringId']) for x in json.load(open(p)) if isinstance(x,dict) and 'stringId' in x)
 except Exception:pass
candidates=[x for x in sorted(src,key=lambda x:x['id']) if x['id']>250030 and x['id'] not in known][:45]
def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers=H)
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:500]}')
for x in candidates:
 ts=[];off=0
 while True:
  d=req(f"/projects/4/translations?languageId=sv&stringId={x['id']}&limit=100&offset={off}");page=[z.get('data',z) for z in d.get('data',[])];ts+=page
  if len(page)<100:break
  off+=100
 x['translations']=ts
 time.sleep(.15)
(B/'batch-122-current-source-and-translations.json').write_text(json.dumps(candidates,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'count':len(candidates),'missing':sum(not x['translations'] for x in candidates),'items':[{'id':x['id'],'identifier':x['identifier'],'source':x['text'],'translations':[t.get('text') for t in x['translations']]} for x in candidates]},ensure_ascii=False,indent=2),flush=True)
