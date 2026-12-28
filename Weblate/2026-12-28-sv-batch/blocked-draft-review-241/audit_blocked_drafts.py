import pathlib,polib,json,re,collections,subprocess,csv
D=pathlib.Path('.')
pairs=[('pokemon-studio','pokemon-studio'),('meadowboard','web'),('rotorflight','rotorflight-configurator'),('yumaplayer','yumaplayer'),('helixscreen','helixscreen')]
tm=json.loads((D/'tm-all-consensus.json').read_text())
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
report={}
for project,comp in pairs:
 base=D/'blocked-draft-input'/project/comp
 if project=='pokemon-studio':base=D/'live-sources'/project/comp
 src=polib.pofile(str(base/'source.po'))
 draft=json.loads((D/(project+'-'+comp+'-argos-draft.json')).read_text())
 name='blocked-qa-'+project
 po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
 issues=[];memory=[];hints=[];lines=[]
 for i,e in enumerate(src):
  v=draft.get(str(i))
  if not v:continue
  po.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v,flags=['fuzzy']))
  lines.append(v.replace('\n',' '))
  ph=lambda s:collections.Counter(re.findall(r'\{\{[^{}]+\}\}|\{[^{}]*\}|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z]',s))
  if ph(e.msgid)!=ph(v):issues.append({'index':i,'kind':'placeholder','source':e.msgid,'draft':v})
  if e.msgid==v:issues.append({'index':i,'kind':'unchanged','source':e.msgid})
  if e.msgid in tm:memory.append({'source':e.msgid,'draft':v,'memory':tm[e.msgid]['sv']})
  words=re.findall(r'\w+',e.msgid.casefold())
  for n in range(1,4):
   for j in range(len(words)-n+1):
    term=' '.join(words[j:j+n])
    if len(term)<5:continue
    for canonical in terms.get(term,()):
     if canonical.casefold() not in v.casefold():hints.append({'index':i,'term':term,'canonical':canonical})
 po.save(str(D/(name+'.po')))
 (D/(name+'-text.txt')).write_text('\n'.join(lines))
 for cmd,ext in [(['hunspell','-d','sv_SE','-l'],'hunspell'),(['svlang','--json','check','--file',name+'-text.txt'],'svlang'),(['l10n-lint','--format','json',name+'.po'],'lint')]:
  r=subprocess.run(cmd,input='\n'.join(lines),text=True,capture_output=True);(D/(name+'-'+ext+'.txt')).write_text(r.stdout)
 (D/(name+'-qa.json')).write_text(json.dumps({'issues':issues,'tm':memory,'terminology_hints':hints},ensure_ascii=False,indent=2))
 report[project]={'source_entries':len(src),'machine_drafts':len(po),'placeholder_issues':sum(x['kind']=='placeholder' for x in issues),'unchanged':sum(x['kind']=='unchanged' for x in issues),'tm_matches':len(memory),'terminology_hints':len(hints),'reviewed':False,'uploaded':False}
 print(project,report[project],flush=True)
(D/'blocked-drafts-qa-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
