import concurrent.futures,json,os,sys,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');ids=json.load(open(B/sys.argv[1]));
def req(path):
 for i in range(7):
  try:
   with urllib.request.urlopen(urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'}),timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry '+path)
def rows(path):
 out=[];off=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');p=[x.get('data',x) for x in d.get('data',[])];out+=p
  if len(p)<100:return out
  off+=100
def get(x):
 s=req(f"/projects/4/strings/{x['id']}")['data'];t=rows(f"/projects/4/translations?languageId=sv&stringId={x['id']}");return s,t
out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as e:
 for x,(s,t) in zip(ids,e.map(get,ids)):
  if s['branchId']!=785 or s['fileId']!=x['fileId']:raise SystemExit('wrong branch/file '+str(x['id']))
  out.append({**s,'translations':t})
(B/'batch-009-current-source-and-translations.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'fetched':len(out),'hasTranslations':sum(bool(x['translations']) for x in out)},ensure_ascii=False))
