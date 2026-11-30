import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-latest/2026-11-30');P=json.load(open(B/'latest-reviewed-409-qa-payload.json'));q=urllib.request.Request(A+'/projects/4/translations/validate-qa-checks',data=json.dumps(P,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
for i in range(7):
 try:
  with urllib.request.urlopen(q,timeout=120) as r:d=json.load(r);break
 except urllib.error.HTTPError as e:
  if e.code==429 or 500<=e.code<600:time.sleep(max(2**i,int(e.headers.get('Retry-After','2'))));continue
  raise RuntimeError(f'{e.code}: {e.read().decode()[:1500]}')
else:raise RuntimeError('retry limit')
(B/'latest-reviewed-409-crowdin-qa.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');rows=[x.get('data',x) for x in d.get('data',[])];summary={'payloadForms':len(P),'qaFlags':len(rows),'categories':{k:sum(x.get('category')==k for x in rows) for k in sorted({x.get('category') for x in rows})},'flags':[{'stringId':x.get('stringId'),'pluralCategoryName':x.get('pluralCategoryName'),'category':x.get('category'),'text':x.get('text'),'translation':x.get('translation')} for x in rows if x.get('category')!='duplicate']};(B/'latest-reviewed-409-crowdin-qa-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False))
