import re,polib,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'noark-modal-review-20270102/baseline.po'))
patterns=[(r'\b(?:kun|bare|utelukkende)\b',r'\b(?:endast|bara|enbart|uteslutande|enaste|enda|uteslutande|inte mer än|får inte|begräns\w*)\b'),(r'\b(?:minst|minimum)\b',r'\b(?:minst|minimum|lägst|eller fler|eller flera|lägsta)\b'),(r'\b(?:maksimalt|høyst|høyst|høyst|maksimum)\b',r'\b(?:högst|maximalt|maximum|max|högsta)\b')]
out=[]
for i,(a,b) in enumerate(patterns):
 for e in po:
  if e.msgstr and re.search(a,e.msgid,re.I) and not re.search(b,e.msgstr,re.I):
   out.append(dict(rule=i,source=e.msgid,target=e.msgstr))
(p/'candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('Candidates',len(out))
for i,x in enumerate(out[:25]):print(i,repr(x['source'][:150]),repr(x['target'][:150]))
