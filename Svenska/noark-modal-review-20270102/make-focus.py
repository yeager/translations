import re,polib,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
focus=polib.POFile();focus.metadata=po.metadata
for e in po:
 if e.msgstr and (re.search(r'\b(?:bør|burde)\b',e.msgid,re.I) and re.search(r'\b(?:ska|skall|måste)\b',e.msgstr,re.I) or re.search(r'\bskal kunne\b',e.msgid,re.I) and not re.search(r'\b(?:ska|skall|måste|må|kräver|skyldig\w*)\b',e.msgstr,re.I)):
  focus.append(e)
focus.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Focused entries',len(focus))
