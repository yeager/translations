import csv,polib,json,re,xml.etree.ElementTree as ET
from pathlib import Path
p=polib.pofile('website-pages-sv.po')
root=Path('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology')
sources={e.msgid.casefold() for e in p}
wanted=set()
for s in sources:
 w=re.findall(r'[\w+-]+',s)
 for n in (2,3,4):
  wanted.update(' '.join(w[i:i+n]) for i in range(len(w)-n+1))
hits=[]
with (root/'termbank-flat.csv').open() as f:
 for r in csv.DictReader(f):
  if r['source'].casefold().strip() in wanted and float(r['confidence'] or 0)>=.95:
   hits.append(r)
Path('website-pages-term-hints.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2))
ET.parse('fdroid-glossary-sv.tbx')
print('Termträffar för manuell bedömning',len(hits))
