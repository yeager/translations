import re,polib,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
rows=[]
for e in po:
 if not e.msgstr:continue
 if re.search(r'\b(?:bør|burde)\b',e.msgid,re.I) and re.search(r'\b(?:ska|skall|måste)\b',e.msgstr,re.I):
  rows.append(dict(source=e.msgid,target=e.msgstr))
(p/'candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('Mixed modality candidates',len(rows))
for i,x in enumerate(rows[:30]):print(i,repr(x['source'][:180]),repr(x['target'][:180]))
