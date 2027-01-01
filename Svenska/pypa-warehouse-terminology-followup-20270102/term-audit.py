from pathlib import Path
import csv,collections,json,polib
p=Path(__file__).parent
terms=collections.defaultdict(list)
with open('/usr/share/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  if float(r['confidence'] or 0)>=.99:
   terms[r['source'].strip().casefold()].append(r['canonical'].strip())
po=polib.pofile(str(p/'original.po'));out=[]
for e in po:
 if e.obsolete or not e.msgstr or len(e.msgid)>70:continue
 a=sorted(set(terms.get(e.msgid.strip().casefold(),[])))
 if a and not any(x.casefold()==e.msgstr.strip().casefold() for x in a):
  out.append({'source':e.msgid,'target':e.msgstr,'terms':a,'context':e.msgctxt,'references':e.occurrences[:3]})
(p/'exact-term-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(len(out),'candidates; differences need contextual review')
