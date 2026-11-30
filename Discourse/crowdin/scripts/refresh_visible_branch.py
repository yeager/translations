#!/usr/bin/env python3
import concurrent.futures,json,os,sys,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin')
if len(sys.argv)!=4:raise SystemExit('usage: refresh_visible_branch.py PROJECT_ID INPUT_JSON LANGUAGE_ID')
pid,inp,lang=sys.argv[1:];p=ROOT/inp;strings=json.load(open(p));token=os.environ['CROWDIN_TOKEN']
def req(path):
 url=API+path
 for i in range(7):
  try:
   q=urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry limit '+path)
def all_rows(path):
 out=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');batch=[z.get('data',z) for z in d.get('data',[])];out+=batch
  if len(batch)<100:return out
  off+=100
def fetch(x):
 src=req(f'/projects/{pid}/strings/{x["id"]}')['data'];trs=all_rows(f'/projects/{pid}/translations?languageId={lang}&stringId={x["id"]}')
 return x['id'],src,trs
by={}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for sid,src,trs in pool.map(fetch,strings):by[sid]=(src,trs)
for x in strings:
 src,trs=by[x['id']]
 if src.get('branchId')!=x.get('branchId') or src.get('fileId')!=x.get('fileId'):raise RuntimeError('branch/file changed '+str(x['id']))
 x.update(src);x['translations']=trs
p.write_text(json.dumps(strings,ensure_ascii=False,indent=2)+'\n')
missing=[x for x in strings if not x['translations'] and x.get('text')]
print(json.dumps({'refreshed':len(strings),'translated':len(strings)-len(missing),'missing':len(missing),'nextIds':[x['id'] for x in missing[:35]]},ensure_ascii=False))
