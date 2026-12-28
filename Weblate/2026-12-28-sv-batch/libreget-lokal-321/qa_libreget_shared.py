import json,subprocess,csv,re,polib
from pathlib import Path
p=polib.pofile('libreget-shared-more-reviewed.po')
text='\n'.join(x.msgstr for x in p)
for cmd,name in [(['hunspell','-d','sv_SE','-l'],'hunspell'),(['svlang','--json','check','--text',text],'svlang')]:
 r=subprocess.run(cmd,input=text,text=True,capture_output=True)
 if r.returncode not in (0,1):raise RuntimeError(name)
 Path('libreget-shared-more-'+name+'.txt').write_text(r.stdout)
tm=json.load(open('tm-all-consensus.json'))
json.dump([{'key':e.msgctxt,'source':e.msgid,'translation':e.msgstr,'memory':tm[e.msgid]['sv']} for e in p if e.msgid in tm],open('libreget-shared-more-tm.json','w'),ensure_ascii=False,indent=2)
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for e in p:
 source_text=e.msgid.casefold();target=e.msgstr.casefold()
 for start in re.finditer(r'(?<!\w)\w',source_text):
  for end in re.finditer(r'\w(?!\w)',source_text[start.start():start.start()+80]):
   source=source_text[start.start():start.start()+end.end()]
   values=terms.get(source,())
   if len(source)>4 and values and not any(v.casefold() in target for v in values):
    h.append({'key':e.msgctxt,'source_term':source,'suggestions':sorted(values)})
json.dump(h,open('libreget-shared-more-term-hints.json','w'),ensure_ascii=False,indent=2)
print('entries',len(p),'term hints',len(h))
