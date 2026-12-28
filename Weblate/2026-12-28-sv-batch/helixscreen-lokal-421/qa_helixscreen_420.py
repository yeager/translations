import pathlib,polib,json,subprocess,csv,re
D=pathlib.Path(__file__).parent
p=polib.pofile(str(D/'helixscreen-reviewed-420.po'))
text='\n'.join(e.msgstr or ' '.join(e.msgstr_plural.values()) for e in p)
(D/'helixscreen-420-text.txt').write_text(text)
for cmd,name in [(['hunspell','-d','sv_SE','-l'],'helixscreen-420-hunspell.txt'),(['svlang','--json','check','--file',str(D/'helixscreen-420-text.txt')],'helixscreen-420-svlang.json')]:
 r=subprocess.run(cmd,input=text,text=True,capture_output=True);(D/name).write_text(r.stdout)
tm=json.loads((D/'tm-all-consensus.json').read_text())
(D/'helixscreen-420-tm.json').write_text(json.dumps([{'source':e.msgid,'translation':e.msgstr or e.msgstr_plural,'memory':tm[e.msgid]['sv']} for e in p if e.msgid in tm],ensure_ascii=False,indent=2))
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for e in p:
 s=e.msgid.casefold();t=(e.msgstr or ' '.join(e.msgstr_plural.values())).casefold()
 for start in re.finditer(r'(?<!\w)\w',s):
  for end in re.finditer(r'\w(?!\w)',s[start.start():start.start()+80]):
   a=s[start.start():start.start()+end.end()]
   if len(a)>4:
    for b in terms.get(a,()):
     if b.casefold() not in t:h.append({'term':a,'canonical':b,'source':e.msgid})
(D/'helixscreen-420-term-hints.json').write_text(json.dumps(h,ensure_ascii=False,indent=2))
print('entries',len(p),'term hints',len(h))
