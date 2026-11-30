import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError(path)
all=[];off=0
while True:
 d=req(f'/projects/4/strings?branchId=244&limit=500&offset={off}');p=[x.get('data',x) for x in d.get('data',[])];all.extend(p)
 if len(p)<500:break
 off+=500;time.sleep(.15)
# String IDs submitted in previous batches; baseline translations are recorded after batch 060.
known={x['stringId'] for x in json.load(open('original/translations/release-244-sv-after-batch-060.json'))}
for pattern in [*B.glob('batch-0*.json'),*Path('reviews/discourse-release/2026-11-29').glob('batch-061-proposed.json')]:
 if '-proposed.json' in pattern.name:
  try: known.update(x['stringId'] for x in json.load(open(pattern)))
  except (KeyError,TypeError): pass
# Focus on MCP error strings in the same release file, skipping already known IDs.
items=[x for x in all if x.get('fileId')==248 and x.get('identifier','').startswith('mcp.errors.') and x['id'] not in known]
items.sort(key=lambda x:x['id'])
ids=[{'id':x['id'],'fileId':x['fileId']} for x in items[:70]]
(B/'batch-071-source-index.json').write_text(json.dumps({'branchId':244,'fileId':248,'retrievedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'stringsFetched':len(all),'remainingCandidates':len(items),'candidates':items[:70]},ensure_ascii=False,indent=2)+'\n')
(B/'batch-071-ids.json').write_text(json.dumps(ids,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'fetchedBranchStrings':len(all),'remainingMcpErrors':len(items),'candidateIds':[x['id'] for x in items[:70]]},ensure_ascii=False))
