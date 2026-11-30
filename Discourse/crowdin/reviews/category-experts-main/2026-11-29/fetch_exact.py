import json,os,time,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('original/batches/category-experts-current-20261129-123135')
rows=[]
for f in (537,539):
 s=json.load(open(base/f'file-{f}-strings.json'))
 for x in s:
  u=f"{API}/projects/93/translations?languageId=sv&stringId={x['id']}&limit=100";q=urllib.request.Request(u,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
  with urllib.request.urlopen(q,timeout=40) as r:data=json.load(r).get('data',[])
  for z in data:
   y=z.get('data',z);rows.append({'stringId':x['id'],'identifier':x['identifier'],'source':x['text'],'context':x.get('context'),'translationId':y.get('id'),'translation':y.get('text'),'pluralCategoryName':y.get('pluralCategoryName')})
  time.sleep(.2)
Path('reviews/category-experts-main/2026-11-29/exact-translations.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
allstr=[x for f in (537,539) for x in json.load(open(base/f'file-{f}-strings.json'))]
for x in allstr:
 if not any(r['stringId']==x['id'] for r in rows):print('MISSING',x['id'],x['identifier'],repr(x['text']))
print('reviewed',len(allstr),'mapped translations',len(rows))
