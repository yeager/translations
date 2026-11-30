#!/usr/bin/env python3
import concurrent.futures,json,os,sys,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin')
if len(sys.argv)!=5:raise SystemExit('usage: enrich_component_snapshot.py PROJECT_ID BRANCH_ID SNAPSHOT_DIR OUTPUT_NAME')
pid,bid,snap,name=sys.argv[1:];base=ROOT/'original/batches'/snap
all_strings=[]
for p in sorted(base.glob('file-*-strings.json')):all_strings+=json.load(open(p))
token=os.environ['CROWDIN_TOKEN']
def fetch(x):
 url=f'{API}/projects/{pid}/translations?languageId=sv&stringId={x["id"]}'
 for i in range(7):
  try:
   q=urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=45) as r:d=json.load(r)
   return x['id'],[z.get('data',z) for z in d.get('data',[])]
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry limit '+str(x['id']))
byid={}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for sid,trs in pool.map(fetch,all_strings):byid[sid]=trs
for x in all_strings:x['translations']=byid[x['id']]
out=ROOT/'reviews'/f'{name}-main'/'2026-11-29'/'live-source-and-translations.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(all_strings,ensure_ascii=False,indent=2)+'\n')
missing=[x for x in all_strings if not x['translations'] and x.get('text')]
print(json.dumps({'output':str(out),'strings':len(all_strings),'missing':len(missing),'translated':len(all_strings)-len(missing),'translatedEmpty':sum(1 for x in all_strings if x['translations'] and not x.get('text'))},ensure_ascii=False))
