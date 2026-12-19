import json,re,subprocess,html,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path(__file__).parent
p=D/'restored-prior-translations-batch-028-and-030-044.delta.po';delta=polib.pofile(str(p));full=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-044.po'))
cat=json.loads((D/'catalog.json').read_text()); by={str(x['stringId']):x for x in cat['entries']}
issues=[];forms=0;rxs={'placeholder':re.compile(r'%(?:\d+|n|L\d+|v|m|USERPROFILE%)'),'markup':re.compile(r'<[^>]+>'),'URL':re.compile(r'https?://[^\s<>"\']+')}
for e in delta:
 sid=e.msgctxt[8:];row=by[sid];srcs=row['source'] if isinstance(row['source'],dict) else {'other':row['source']};targets=e.msgstr_plural.items() if e.msgid_plural else [('other',e.msgstr)]
 if e.msgid_plural and set(e.msgstr_plural)!={0,1}:issues.append({'stringId':sid,'check':'plural-form-count'})
 for form,tgt in targets:
  src=srcs.get('one' if form==0 else form,srcs.get('other',''));forms+=1
  for name,rx in rxs.items():
   if sorted(rx.findall(src))!=sorted(rx.findall(tgt)):issues.append({'stringId':sid,'form':form,'check':name})
  if src.count('&')!=tgt.count('&'):issues.append({'stringId':sid,'form':form,'check':'accelerators'})
  if src.count('\\n')!=tgt.count('\\n') or src.count('\n')!=tgt.count('\n'):issues.append({'stringId':sid,'form':form,'check':'line-breaks'})
  if bool(src[:1].isspace())!=bool(tgt[:1].isspace()) or bool(src[-1:].isspace())!=bool(tgt[-1:].isspace()):issues.append({'stringId':sid,'form':form,'check':'boundary-whitespace'})
(D/'structural-check-restored-prior-044.json').write_text(json.dumps({'entries':len(delta),'forms':forms,'issues':issues,'passed':not issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit('structural errors in restored prior entries')
for label,file in [('delta',p),('full',D/'existing-reviewed-with-corrections-new-batch-044.po')]:
 r=subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',str(file)],capture_output=True,text=True)
 (D/f'msgfmt-{label}-restored-prior-044.log').write_text(r.stdout+r.stderr)
 if r.returncode:raise SystemExit('msgfmt failed: '+label+' '+r.stderr)
 for name,extra in [('',[]),('-terminology',['--terminology','--glossary',str(D/'terminology.tsv')])]:
  r=subprocess.run(['l10n-lint','--language','sv','--format','json',*extra,str(file)],capture_output=True,text=True)
  (D/f'l10n-lint-{label}{name}-restored-prior-044.json').write_text(r.stdout+'\n'+r.stderr)
  if r.returncode not in (0,1,2):raise SystemExit('l10n-lint failed unexpectedly '+label+name)
texts=[e.msgstr for e in delta if e.msgstr]
(D/'restored-prior-044-hunspell-input.txt').write_text('\n'.join(texts)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(D/'restored-prior-044-hunspell-input.txt')],capture_output=True,text=True,check=True)
(D/'hunspell-restored-prior-044.txt').write_text(h.stdout)
natural=[]
for e in delta:
 r=subprocess.run(['svlang','--json','natural','--text='+e.msgstr],capture_output=True,text=True)
 try:o=json.loads(r.stdout)
 except Exception:o={'raw':r.stdout,'stderr':r.stderr}
 natural.append({'stringId':e.msgctxt[8:],'target':e.msgstr,'exit':r.returncode,'result':o})
(D/'svlang-natural-restored-prior-044.json').write_text(json.dumps(natural,ensure_ascii=False,indent=2)+'\n')
# TBX matcher mirrors QOwnNotes project's existing batch check, allowing legitimate Swedish inflections.
root=ET.parse(D/'terms.tbx').getroot();terms=[]
for te in root.findall('.//termEntry'):
 en=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='en']/tig/term");sv=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='sv']/tig/term")
 if en is not None and sv is not None:terms.append((en.text or '',sv.text or ''))
def has_term(term,tgt):
 term=term.lower();tgt=tgt.lower()
 if term=='anteckning':return bool(re.search(r'(?<!\w)anteckning[a-zåäö]*(?!\w)',tgt))
 if term=='bilaga':return bool(re.search(r'(?<!\w)bilag(?:a|an|or|orna|elänk(?:en|ar|arna)?)',tgt))
 if term=='serverapp':return bool(re.search(r'(?<!\w)serverapp(?:en|ens)?',tgt))
 if term=='undermapp för anteckningar':return bool(re.search(r'(?<!\w)undermapp(?:en|ar|arna)? för anteckningar',tgt))
 return bool(re.search(r'(?<!\w)'+re.escape(term),tgt))
def termchecks(entries):
 out=[]
 for e in entries:
  if not e.msgctxt or not e.msgctxt.startswith('Crowdin:') or not e.msgid:continue
  sid=e.msgctxt[8:];row=by.get(sid)
  if not row:continue
  srcdata=row['source'];srcforms=srcdata if isinstance(srcdata,dict) else {'other':srcdata};targets=e.msgstr_plural.items() if e.msgid_plural else [('other',e.msgstr)]
  for form,tgttext in targets:
   if not tgttext:continue
   source=srcforms.get('one' if form==0 else 'other',srcforms.get('other',''));clean=html.unescape(re.sub(r'<[^>]+>','',source)).lower();target=html.unescape(re.sub(r'<[^>]+>','',tgttext)).lower()
   for en,sv in terms:
    if en and re.search(r'(?<!\w)'+re.escape(en.lower())+r'(?!\w)',clean):out.append({'stringId':sid,'sourceTerm':en,'requiredTerm':sv,'target':tgttext,'passed':has_term(sv,target)})
  
 return out
checks=termchecks(delta);fullchecks=termchecks(full)
(D/'tbx-term-check-restored-prior-044.json').write_text(json.dumps({'termEntries':len(root.findall('.//termEntry')),'checks':len(checks),'mismatches':[x for x in checks if not x['passed']],'passed':all(x['passed'] for x in checks)},ensure_ascii=False,indent=2)+'\n')
(D/'tbx-term-check-full-restored-prior-044.json').write_text(json.dumps({'termEntries':len(root.findall('.//termEntry')),'checks':len(fullchecks),'mismatches':[x for x in fullchecks if not x['passed']],'passed':all(x['passed'] for x in fullchecks)},ensure_ascii=False,indent=2)+'\n')
summary={'entries':len(delta),'forms':forms,'structuralIssues':issues,'hunspellCandidates':sorted(set(h.stdout.splitlines())),'svlangRows':len(natural),'svlangNonzero':sum(bool(x['exit']) for x in natural),'tbxChecks':len(checks),'tbxMismatches':[x for x in checks if not x['passed']],'fullTbxChecks':len(fullchecks),'fullTbxMismatches':sum(not x['passed'] for x in fullchecks)}
(D/'validation-summary-restored-prior-044.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
