import concurrent.futures,json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');ss=json.load(open(B/'latest-remaining-61-source.json'))
def req(path):
 for i in range(7):
  try:
   with urllib.request.urlopen(urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'}),timeout=45) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
   raise
 raise RuntimeError('retry '+path)
def rows(path):
 out=[];o=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={o}');z=[x.get('data',x) for x in d.get('data',[])];out+=z
  if len(z)<100:return out
  o+=100
def get(x):return req(f"/projects/4/strings/{x['id']}")['data'],rows(f"/projects/4/translations?languageId=sv&stringId={x['id']}")
res=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for s,(src,trs) in zip(ss,ex.map(get,ss)):
  if src.get('branchId')!=785 or src.get('text')!=s.get('text'):raise RuntimeError('source mismatch '+str(s['id']))
  res.append({**src,'translations':trs})
(B/'latest-remaining-61-fresh.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'checked':len(res),'hasTranslation':sum(bool(x['translations']) for x in res),'none':sum(not x['translations'] for x in res),'sampleNone':[x['id'] for x in res if not x['translations']][:20]}))
