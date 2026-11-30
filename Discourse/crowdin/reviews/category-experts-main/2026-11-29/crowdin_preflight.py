import json,os,time,urllib.request,urllib.error,glob
from pathlib import Path
base=Path('reviews/category-experts-main/2026-11-29');props=json.load(open(base/'proposed-translations.json'));API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
def get(path):
 q=urllib.request.Request(API+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 for n in range(6):
  try:
   with urllib.request.urlopen(q,timeout=40) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise
raise_on=[]
latest=Path(sorted(glob.glob('original/batches/category-experts-preupload-current-*'))[-1]);strs={x['id']:x for f in (537,539) for x in json.load(open(latest/f'file-{f}-strings.json'))}
previous={(x['stringId'],x.get('pluralCategoryName')):x for x in json.load(open(base/'exact-translations.json'))}
newids={101743,101745,121903,150419,150421,101582,102891}
fresh=[]
for p in props:
 sid=p['stringId'];s=get(f'/projects/93/strings/{sid}')['data'];plural=p.get('pluralCategoryName');expected=strs[sid]['text']
 current_source=s['text'][plural] if plural and isinstance(s['text'],dict) else s['text']
 original_source=expected[plural] if plural and isinstance(expected,dict) else expected
 if current_source!=original_source:raise SystemExit(f'SOURCE CHANGED {sid}: {current_source!r}')
 rows=get(f'/projects/93/translations?languageId=sv&stringId={sid}&limit=100').get('data',[]);rows=[x.get('data',x) for x in rows]
 if sid in newids:
  if rows:raise SystemExit(f'NEW STRING NOW HAS TRANSLATION {sid}: {rows}')
 else:
  old=previous[(sid,plural)]['translation']
  if not any(x['text']==old and x.get('pluralCategoryName')==plural for x in rows):raise SystemExit(f'CURRENT TRANSLATION CHANGED {sid}: {rows}')
 fresh.append({'stringId':sid,'source':current_source,'currentTranslations':rows})
 time.sleep(.3)
(base/'preupload-fresh-check.json').write_text(json.dumps(fresh,ensure_ascii=False,indent=2)+'\n')
qa=get('/projects/93/translations/validate-qa-checks') if False else None
body=[{k:p[k] for k in ('stringId','languageId','text')}|({'pluralCategoryName':p['pluralCategoryName']} if p.get('pluralCategoryName') else {}) for p in props]
req=urllib.request.Request(API+'/projects/93/translations/validate-qa-checks',data=json.dumps(body,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
for n in range(6):
 try:
  with urllib.request.urlopen(req,timeout=45) as r:qa=json.load(r)
  break
 except urllib.error.HTTPError as e:
  if e.code==429 or e.code>=500:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
  raise
(base/'crowdin-qa-preflight.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print('fresh_rows',len(fresh),'preflight_findings',len(qa.get('data',[])))
print(json.dumps(qa,ensure_ascii=False,indent=2))
