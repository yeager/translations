import json,os,time,urllib.request,urllib.error
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN']
def rows(path):
 a=[];off=0
 while 1:
  q=urllib.request.Request(A+path+f'&limit=100&offset={off}',headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
  for i in range(7):
   try:
    with urllib.request.urlopen(q,timeout=60) as r:d=json.load(r);break
   except urllib.error.HTTPError as e:
    if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
    raise
  z=[x.get('data',x) for x in d.get('data',[])];a+=z
  if len(z)<100:return a
  off+=100
f=rows('/projects/4/files?branchId=785');print('count',len(f));
for x in f: print(json.dumps(x,ensure_ascii=False))
