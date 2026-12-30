from pathlib import Path
from collections import defaultdict, Counter
import csv, polib, re
r=Path(__file__).parent
src=polib.pofile(str(r/'base.en.po'))
sv=polib.pofile(str(r/'base.sv.po'))
qa=polib.pofile(str(r/'qa.po'))
assert len({e.msgid for e in sv})==len(sv)
english=defaultdict(set)
for e in src:english[e.msgid].add(e.msgstr)
patterns=[r'\$\{\{[^{}]+\}\}',r'\{[a-zA-Z_][\w.:]*\}',r'%(?:\([^)]+\))?[\d.]*[sdif]']
for e in qa:
 for pat in patterns:
  assert Counter(re.findall(pat,e.msgid))==Counter(re.findall(pat,e.msgstr)),e.msgctxt
 assert e.msgid.count(chr(10))==e.msgstr.count(chr(10)),e.msgctxt
 assert len(english[e.msgctxt])==1,e.msgctxt
with (r/'untranslated.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['key','status'])
 for e in sv:
  if not e.msgstr:w.writerow([e.msgid,'conflicting source' if len(english[e.msgid])>1 else 'pending review'])
print('Unique keys',len(sv),'translated',len(qa),'pending',len(sv)-len(qa))
