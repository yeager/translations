import json,glob
from pathlib import Path
B=Path('reviews/discourse-latest/2026-11-30');P=[]
for f in sorted(glob.glob('reviews/discourse-latest/2026-11-29/batch-*-proposed.json')):
 for x in json.load(open(f)):
  P.append({'stringId':x['stringId'],'languageId':'sv','text':x['text'],'pluralCategoryName':x.get('pluralCategoryName')})
for file in ['latest-remaining-fresh.json','latest-remaining-61-fresh.json']:
 D=json.load(open(B/file))
 for s in D:
  # where a reviewed correction exists, validate the correction; otherwise validate one current version per string.
  if file=='latest-remaining-fresh.json': review=json.load(open(B/'latest-remaining-row-review.json'))['entries']
  else: review=json.load(open(B/'latest-remaining-61-row-review.json'))['entries']
  item=next(x for x in review if x['stringId']==s['id']);text=item['reviewedText'] if item['decision']=='revise' else s['translations'][0]['text']
  if isinstance(s['text'],dict):
   for t in s['translations']:P.append({'stringId':s['id'],'languageId':'sv','text':t['text'],'pluralCategoryName':t['pluralCategoryName']})
  else:P.append({'stringId':s['id'],'languageId':'sv','text':text})
P=[{k:v for k,v in x.items() if v is not None} for x in P]
ids=[x['stringId'] for x in P];print('payload',len(P),'unique string IDs',len(set(ids)))
if len(set(ids))!=404:raise SystemExit('latest 404 coverage mismatch')
(B/'latest-full-qa-payload.json').write_text(json.dumps(P,ensure_ascii=False,indent=2)+'\n')
