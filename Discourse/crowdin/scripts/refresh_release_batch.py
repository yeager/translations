#!/usr/bin/env python3
import concurrent.futures,json,os,sys,time,urllib.error,urllib.request
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin')
if len(sys.argv)!=4:raise SystemExit('usage: refresh_release_batch.py BATCH_IDS_JSON OUTPUT_JSON LANGUAGE_ID')
ids=json.load(open(ROOT/sys.argv[1]));out=ROOT/sys.argv[2];lang=sys.argv[3];token=os.environ['CROWDIN_TOKEN']
def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retries exhausted: '+path)
def rows(path):
 a=[];offset=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={offset}');z=[x.get('data',x) for x in d.get('data',[])];a+=z
  if len(z)<100:return a
  offset+=100
def get(x):
 s=req(f'/projects/4/strings/{x["id"]}')['data'];t=rows(f'/projects/4/translations?languageId={lang}&stringId={x["id"]}')
 return x['id'],s,t
res={}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for sid,s,t in pool.map(get,ids):res[sid]=(s,t)
out.parent.mkdir(parents=True,exist_ok=True);fresh=[]
for x in ids:
 s,t=res[x['id']]
 if s.get('branchId')!=244 or s.get('fileId')!=x.get('fileId'):raise RuntimeError('branch/file changed '+str(x['id']))
 fresh.append({**s,'translations':t})
out.write_text(json.dumps(fresh,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'fresh':len(fresh),'translatedBeforeBatch':sum(bool(x['translations']) for x in fresh),'output':str(out)},ensure_ascii=False))
