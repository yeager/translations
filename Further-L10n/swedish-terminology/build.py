"""Build the contextual Swedish terminology list from project review decisions."""
from pathlib import Path
import csv,collections,json,polib
root=Path(__file__).resolve().parents[1]
projects=root/'further-l10n/work-20261227'
out=Path(__file__).resolve().parent
rows=[]
for file in sorted(projects.glob('*/terminology.tsv')):
 with file.open(newline='') as h:
  for row in csv.DictReader(h,delimiter='\t'):
   rows.append((file.parent.name,row['English'],row['Swedish'],row.get('Context','')))
with (out/'contextual-terms.tsv').open(newline='') as h:
 for row in csv.DictReader(h,delimiter='\t'):
  entry=(row['project'],row['English'],row['Swedish'],row['context'])
  if entry not in rows:rows.append(entry)
with (out/'terminology.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['project','English','Swedish','context']);w.writerows(rows)
terms=collections.defaultdict(list)
for project,en,sv,context in rows:terms[en.casefold()].append({'project':project,'sv':sv,'context':context})
(out/'terminology.json').write_text(json.dumps(terms,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
leads=[]
for project in ['homepage','woodpecker','dockge','karakeep','dawarich','lobehub-review']:
 for e in polib.pofile(str(projects/project/'qa/catalog.po')):
  term=terms.get(e.msgid.strip().casefold())
  if not term:continue
  if e.msgstr.strip().casefold() not in {x['sv'].casefold() for x in term}:
   leads.append({'project':project,'key':e.msgctxt,'source':e.msgid,'target':e.msgstr,'candidates':term})
(out/'review-leads.json').write_text(json.dumps(leads,ensure_ascii=False,indent=2)+'\n')
print(len(rows),'contextual terms;',len(leads),'exact-label review leads')
