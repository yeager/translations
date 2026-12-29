import polib,json,subprocess,csv,re
p=polib.pofile('openhangar-weblate-441.po')
changes=json.load(open('openhangar-review-441.json'))
ids={c['source'] for c in changes}
d=polib.POFile();d.metadata=p.metadata
for e in p:
 if e.msgid in ids:d.append(e)
d.save('openhangar-delta-441.po')
t='\n'.join(c['after'] for c in changes)+'\n'
for cmd,name in [(['hunspell','-d','sv_SE','-l'],'hunspell.txt'),(['svlang','--json','check','--file','openhangar-441-text.txt'],'svlang.json'),(['l10n-lint','--format','json','openhangar-delta-441.po'],'lint.json')]:
 r=subprocess.run(cmd,input=t,text=True,capture_output=True)
 open('openhangar-441-'+name,'w').write(r.stdout)
 print(cmd[0],r.returncode,len(r.stdout))
tm=json.load(open('tm-all-consensus.json'))
json.dump([{'source':c['source'],'translation':c['after'],'memory':tm[c['source']]['sv']} for c in changes if c['source'] in tm],open('openhangar-441-tm.json','w'),ensure_ascii=False,indent=2)
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try: confidence=float(r.get('confidence',0))
  except ValueError: continue
  if confidence>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for c in changes:
 for s,bs in terms.items():
  if len(s)>4 and re.search(r'(?<!\w)'+re.escape(s)+r'(?!\w)',c['source'].casefold()):
   for b in bs:
    if b.casefold() not in c['after'].casefold():h.append({'term':s,'canonical':b,'source':c['source']})
json.dump(h,open('openhangar-441-terms.json','w'),ensure_ascii=False,indent=2)
