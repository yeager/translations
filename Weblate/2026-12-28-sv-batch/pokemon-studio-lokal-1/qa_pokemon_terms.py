import json,csv,re,polib,pathlib,subprocess,collections,xml.etree.ElementTree as ET
P=pathlib.Path
p=polib.pofile('pokemon-studio-reviewed.po')
tm=json.loads(P('tm-all-consensus.json').read_text())
P('pokemon-studio-review-tm.json').write_text(json.dumps([{'source':e.msgid,'translation':e.msgstr,'memory':tm[e.msgid]['sv']} for e in p if e.msgid in tm],ensure_ascii=False,indent=2))
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for e in p:
 words=re.findall(r'\w+',e.msgid.casefold())
 for n in range(1,4):
  for i in range(len(words)-n+1):
   t=' '.join(words[i:i+n])
   for v in terms.get(t,()):
    if len(t)>4 and v.casefold() not in e.msgstr.casefold():h.append({'index':e.msgctxt,'term':t,'canonical':v})
P('pokemon-studio-review-terms.json').write_text(json.dumps(h,ensure_ascii=False,indent=2))
print('TM',sum(e.msgid in tm for e in p),'terminologiförslag',len(h))
