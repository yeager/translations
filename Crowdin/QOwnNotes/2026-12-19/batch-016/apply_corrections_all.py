import json,polib
from pathlib import Path
D=Path(__file__).parent;po=polib.pofile(str(D/'existing-full.po'));by={e.msgctxt.removeprefix('Crowdin:'):e for e in po if e.msgctxt};counts=[]
batch2=json.load(open(D/'batch-002-review.json')); counts.append(len(batch2))
for d in batch2:
 e=by[str(d['stringId'])]
 if d.get('plural'):
  for idx,form in enumerate(('one','other')):
   target=d['plural'][form]
   if e.msgstr_plural[idx] and e.msgstr_plural[idx] != target: raise SystemExit(f'batch 2 local plural target conflict {d["stringId"]}/{form}')
   e.msgstr_plural[idx]=target
 else:
  if e.msgstr and e.msgstr != d['target']: raise SystemExit(f'batch 2 local target conflict {d["stringId"]}')
  e.msgstr=d['target']
sets=[('corrections-batch-001.json',False),('corrections-review-batch-002.json',False),('corrections-review-batch-003.json',False),('corrections-review-batch-004.json',False),('corrections-batch-005.json',False),('corrections-review-batch-006.json',False),('corrections-review-batch-007.json',False),('corrections-review-batch-008.json',False)]
for fn,_ in sets:
 rows=json.load(open(D/fn));counts.append(len(rows))
 for d in rows:
  e=by[str(d['stringId'])];e.flags=[x for x in e.flags if x!='fuzzy']
  if d.get('plural'):
   for idx,form in enumerate(('one','other')):e.msgstr_plural[idx]=d['plural'][form]
  else:e.msgstr=d['target']
new=json.load(open(D/'batch-005-review.json'))+json.load(open(D/'batch-006-review.json'))+json.load(open(D/'batch-007-review.json'))+json.load(open(D/'new-batch-008-review.json'))+json.load(open(D/'new-batch-009-review.json'))+json.load(open(D/'new-batch-010-review.json'))+json.load(open(D/'new-batch-011-review.json'))+json.load(open(D/'new-batch-012-review.json'))+json.load(open(D/'new-batch-013-review.json'))+json.load(open(D/'new-batch-014-review.json'))+json.load(open(D/'new-batch-015-review.json'))+json.load(open(D/'new-batch-016-review.json'));added=[]
for d in new:
 e=by[str(d['stringId'])]
 if d.get('plural'):
  for idx,form in enumerate(('one','other')):
   target=d['plural'][form]
   if e.msgstr_plural[idx] and e.msgstr_plural[idx] != target: raise SystemExit(f'local plural target conflict {d["stringId"]}/{form}: {e.msgstr_plural[idx]!r}')
   e.msgstr_plural[idx]=target
 else:
  if e.msgstr and e.msgstr != d['target']: raise SystemExit(f'local target conflict {d["stringId"]}: {e.msgstr!r}')
  e.msgstr=d['target']
 e.flags=[x for x in e.flags if x!='fuzzy'];added.append(d['stringId'])
out=D/'existing-reviewed-with-corrections.po';po.save(str(out));print(json.dumps({'sets':counts,'appliedRows':sum(counts),'newStrings':len(added),'file':out.name}))
