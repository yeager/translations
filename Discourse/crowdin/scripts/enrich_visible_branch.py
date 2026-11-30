#!/usr/bin/env python3
import concurrent.futures,json,os,sys,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin')
if len(sys.argv)!=5:raise SystemExit('usage: enrich_visible_branch.py PROJECT_ID SNAPSHOT_DIR OUTPUT_PATH LANGUAGE_ID')
pid,snap,out,lang=sys.argv[1:];base=ROOT/'original/batches'/snap;strings=[]
for p in sorted(base.glob('file-*-strings.json')):strings += [x for x in json.load(open(p)) if not x.get('isHidden')]
token=os.environ['CROWDIN_TOKEN']
def fetch(x):
 url=f'{API}/projects/{pid}/translations?languageId={lang}&stringId={x["id"]}'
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
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for sid,trs in pool.map(fetch,strings):byid[sid]=trs
for x in strings:x['translations']=byid[x['id']]
p=ROOT/out;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(strings,ensure_ascii=False,indent=2)+'\n')
missing=[x for x in strings if not x['translations'] and x.get('text')]
print(json.dumps({'output':str(p),'visibleStrings':len(strings),'missing':len(missing),'translated':len(strings)-len(missing)},ensure_ascii=False))
