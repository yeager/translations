import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');D=json.load(open(B/'latest-remaining-61-fresh.json'));payload=[]
for s in D:
 for t in s['translations']:
  p={'stringId':s['id'],'languageId':'sv','text':t['text']}
  if t.get('pluralCategoryName'):p['pluralCategoryName']=t['pluralCategoryName']
  payload.append(p)
req=urllib.request.Request(A+'/projects/4/translations/validate-qa-checks',data=json.dumps(payload,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
for i in range(7):
 try:
  with urllib.request.urlopen(req,timeout=90) as r:d=json.load(r);break
 except urllib.error.HTTPError as e:
  if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
  raise RuntimeError(f'{e.code}: {e.read().decode()}')
else:raise RuntimeError('retry limit')
(B/'latest-remaining-61-qa.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');rows=[x.get('data',x) for x in d.get('data',[])];print(json.dumps({'checked':len(payload),'flags':len(rows),'byCategory':{k:sum(x.get('category')==k for x in rows) for k in sorted({x.get('category') for x in rows})},'items':[{'id':x.get('stringId'),'category':x.get('category'),'text':x.get('text'),'translation':x.get('translation')} for x in rows]},ensure_ascii=False))
