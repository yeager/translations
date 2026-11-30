#!/usr/bin/env python3
import concurrent.futures,json,os,time,urllib.request,urllib.error,socket
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin');API='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];ids=json.load(open(ROOT/'reviews/discourse-release/2026-11-30/source-missing.json'))
unique={ (x['projectId'],x['branchId'],x['stringId']):x for x in ids }
def get(k):
 pid,bid,sid=k;path=f'/projects/{pid}/strings/{sid}'
 for i in range(7):
  try:
   q=urllib.request.Request(API+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=60) as h:d=json.load(h)['data']
   if d.get('branchId')!=bid:raise RuntimeError(f'wrong branch source for {k}: {d.get("branchId")}')
   return k,d
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise
  except (urllib.error.URLError,socket.timeout,TimeoutError):time.sleep(2**i)
 raise RuntimeError('retries exhausted '+str(k))
results={}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for i,(k,d) in enumerate(pool.map(get,unique),1):
  results[k]=d
  if i%25==0:print(f'Fetched {i}/{len(unique)} missing sources',flush=True)
(ROOT/'reviews/discourse-release/2026-11-30/missing-sources-live.json').write_text(json.dumps([{'key':k,'source':v} for k,v in results.items()],ensure_ascii=False,indent=2)+'\n')
print('verified',len(results),'current missing sources')
