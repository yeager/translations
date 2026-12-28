import polib,json,csv,re,pathlib,subprocess
tm=json.load(open('tm-all-consensus.json'));terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
for project in ['helixscreen','meadowboard','openhangar']:
 p=polib.pofile('repaired-qa-'+project+'.po');mem=[];h=[]
 for i,e in enumerate(p):
  s=e.msgid;t=e.msgstr or ' '.join(e.msgstr_plural.values())
  if s in tm:mem.append({'index':i,'source':s,'draft':t,'memory':tm[s]['sv']})
  words=re.findall(r'\w+',s.casefold())
  for n in range(1,4):
   for j in range(len(words)-n+1):
    term=' '.join(words[j:j+n])
    if len(term)<5:continue
    for canonical in terms.get(term,()):
     if canonical.casefold() not in t.casefold():h.append({'index':i,'term':term,'canonical':canonical})
 json.dump({'tm':mem,'term_hints':h},open('repaired-qa-'+project+'-terminology.json','w'),ensure_ascii=False,indent=2)
 r=subprocess.run(['msgfmt','--check','--use-fuzzy','-o','/dev/null','repaired-qa-'+project+'.po'],capture_output=True,text=True)
 pathlib.Path('repaired-qa-'+project+'-msgfmt.txt').write_text(r.stderr)
 print(project,len(p),'TM',len(mem),'terms',len(h),'msgfmt',r.returncode,flush=True)
