#!/usr/bin/env python3
import json,os,time,urllib.request,urllib.error
from pathlib import Path
if len(__import__('sys').argv)!=5:raise SystemExit('usage: fetch_branch_translations.py PROJECT LANG BRANCH OUTPUT')
project,lang,branch,out=__import__('sys').argv[1:]; token=os.environ['CROWDIN_TOKEN']; base=f'https://discourse.api.crowdin.com/api/v2/projects/{project}/languages/{lang}/translations?branchId={branch}'
rows=[];offset=0
while True:
 req=urllib.request.Request(base+f'&limit=500&offset={offset}',headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 for attempt in range(7):
  try:
   with urllib.request.urlopen(req,timeout=60) as r: data=json.load(r);break
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(int(e.headers.get('Retry-After','2')),2**attempt));continue
   raise
 else:raise RuntimeError('API retries exhausted')
 page=[x.get('data',x) for x in data.get('data',[])];rows+=page
 print(f'Fetched {len(rows)} branch translations',flush=True)
 if len(page)<500:break
 offset+=500
Path(out).parent.mkdir(parents=True,exist_ok=True);Path(out).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Saved',len(rows),'to',out)
