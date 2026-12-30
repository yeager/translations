from pathlib import Path
from collections import Counter
import polib,re
r=Path(__file__).parent
p=polib.pofile(str(r/'qa.po'))
pattern=re.compile(r'\{[\w]+\}')
issues=[]
for e in p:
 if Counter(pattern.findall(e.msgid))!=Counter(pattern.findall(e.msgstr)) or e.msgid.count('\n')!=e.msgstr.count('\n'):
  issues.append(e.msgctxt)
print('Checked',len(p),'entries; mismatches',issues)
raise SystemExit(bool(issues))
