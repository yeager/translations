import json,polib,csv,re
from pathlib import Path
p=Path('weblate-sv-batch-20261228/rotorflight-adjustments-review-20261229')
rows=json.loads((p/'reviewed.json').read_text())
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for r in rows:po.append(polib.POEntry(msgctxt=r['key'],msgid=r['source'],msgstr=r['after']))
po.save(str(p/'review.po'));(p/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
terms={}
with open('gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for r in rows:
 words=re.findall(r'\w+',r['source'].casefold())
 for n in range(1,4):
  for i in range(len(words)-n+1):
   t=' '.join(words[i:i+n])
   for v in terms.get(t,()):
    if len(t)>4 and v.casefold() not in r['after'].casefold():h.append({'key':r['key'],'term':t,'canonical':v})
(p/'term-hints.json').write_text(json.dumps(h,ensure_ascii=False,indent=2)+'\n')
