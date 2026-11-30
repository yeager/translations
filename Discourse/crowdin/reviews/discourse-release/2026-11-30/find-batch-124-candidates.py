import concurrent.futures,json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path(__file__).parent;H={'Authorization':'Bearer '+T,'Accept':'application/json'}
def get(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers=H)
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:500]}')
 raise RuntimeError('retry limit '+path)
def page(off):
 d=get(f'/projects/4/strings?branchId=244&limit=100&offset={off}')
 return off,[x.get('data',x) for x in d.get('data',[])]
offsets=range(20000,21600,100);pages={}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for off,rows in ex.map(page,offsets):pages[off]=rows
source=sorted([s for rows in pages.values() for s in rows if s.get('fileId')==2371],key=lambda s:s['id'])
(B/'batch-124-recent-source-index.json').write_text(json.dumps({'branchId':244,'retrievedAt':'2026-11-30','offsetStart':20000,'offsetEnd':21599,'sourceRows':sum(map(len,pages.values())),'fileId':2371,'strings':source},ensure_ascii=False,indent=2)+'\n')
known={x['stringId'] for x in json.load(open('Discourse/crowdin/original/translations/release-244-sv-current-20261130-latest.json'))}
for p in B.glob('batch-*-proposed.json'):
 try:known.update(int(x['stringId']) for x in json.load(open(p)) if isinstance(x,dict) and 'stringId' in x)
 except Exception:pass
candidates=[s for s in source if s['id'] not in known and not s.get('isHidden') and not s.get('isDuplicate')]
print(json.dumps({'branchRows':sum(map(len,pages.values())),'fileRows':len(source),'candidateCountUsingTranslationSnapshotAndBatches':len(candidates),'candidates':[{'id':s['id'],'identifier':s.get('identifier'),'source':s.get('text'),'hasPlurals':s.get('hasPlurals')} for s in candidates[:80]]},ensure_ascii=False,indent=2),flush=True)
