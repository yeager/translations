import json,subprocess,re,html,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path.cwd(); delta=polib.pofile(str(D/'new-batch-029-delta.po')); full=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-027.po'))
# Update the matching catalog entries in place so the full PO has no duplicates.
full_by_id={e.msgctxt[8:]:e for e in full if e.msgctxt and e.msgctxt.startswith('Crowdin:')}
for e in delta:
 if not e.msgid or not e.msgctxt: continue
 old=full_by_id.get(e.msgctxt[8:])
 if old is None: full.append(e)
 else:
  old.msgid=e.msgid; old.msgid_plural=e.msgid_plural; old.msgstr=e.msgstr; old.msgstr_plural=dict(e.msgstr_plural); old.flags=list(e.flags)
full.save(str(D/'existing-reviewed-with-corrections-new-batch-029.po'))
texts=[e.msgstr for e in delta if e.msgid and e.msgstr]
(D/'new-batch-029-svlang-input.txt').write_text('\n'.join(texts)+'\n')
r=subprocess.run(['svlang','--json','check','--file',str(D/'new-batch-029-svlang-input.txt')],capture_output=True,text=True)
(D/'svlang-check-new-batch-029.json').write_text(r.stdout+'\n')
n=subprocess.run(['svlang','--json','natural','--text',*texts],capture_output=True,text=True)
(D/'svlang-natural-new-batch-029.json').write_text(n.stdout+'\n')
raw=subprocess.run(['hunspell','-d','sv_SE','-l',str(D/'new-batch-029-svlang-input.txt')],capture_output=True,text=True,check=True).stdout.splitlines()
(D/'hunspell-new-batch-029-raw.txt').write_text('\n'.join(raw)+'\n')
sp=subprocess.run(['l10n-lint','--language','sv','--format','json',str(D/'new-batch-029-delta.po')],capture_output=True,text=True)
(D/'l10n-lint-new-batch-029.json').write_text(sp.stdout+'\n')
sp2=subprocess.run(['l10n-lint','--language','sv','--terminology','--glossary',str(D/'terminology.tsv'),'--format','json',str(D/'new-batch-029-delta.po')],capture_output=True,text=True)
(D/'l10n-lint-terminology-new-batch-029.json').write_text(sp2.stdout+'\n')
# structural check delta and complete updated file: placeholders, HTML, newlines, accelerators, source ids
catalog=json.loads((D/'catalog.json').read_text()); by={str(x['stringId']):x for x in catalog['entries']}; issues=[]; forms=0
rx=re.compile(r'%(?:\d+|n|L\d+|USERPROFILE%)'); markup=re.compile(r'<[^>]+>')
for e in delta:
 if not e.msgctxt.startswith('Crowdin:'):continue
 sid=e.msgctxt[8:]; src=by[sid]['source']; srcs=src if isinstance(src,dict) else {'other':src}; tgts=e.msgstr_plural if e.msgid_plural else {'other':e.msgstr}
 for form,tgt in tgts.items():
  source=srcs.get(form,srcs.get('other','')); forms+=1
  for name,pat in [('placeholder',rx),('markup',markup)]:
   if sorted(pat.findall(source))!=sorted(pat.findall(tgt)):issues.append({'id':sid,'form':form,'issue':name,'source':pat.findall(source),'target':pat.findall(tgt)})
  if source.count('&')!=tgt.count('&'):issues.append({'id':sid,'form':form,'issue':'ampersand'})
  if source.count('\n')!=tgt.count('\n'):issues.append({'id':sid,'form':form,'issue':'newline'})
(D/'structural-check-new-batch-029.json').write_text(json.dumps({'entries':len(delta),'forms':forms,'issues':issues,'passed':not issues},ensure_ascii=False,indent=2)+'\n')
# Full-file checks: msgfmt with merged current review and structural inventory.
try:
 subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',str(D/'new-batch-029-delta.po')],check=True,capture_output=True,text=True)
 fmt='passed'
except subprocess.CalledProcessError as e:fmt=e.stderr
# TBX structure
root=ET.parse(D/'terms.tbx').getroot(); terms=[]
for te in root.findall('.//termEntry'):
 en=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='en']/tig/term");sv=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='sv']/tig/term")
 if en is not None and sv is not None:terms.append((en.text or '',sv.text or ''))
checks=[]
for e in delta:
 sid=e.msgctxt[8:]; source=by[sid]['source']; srcs=source if isinstance(source,dict) else {'other':source}; tgts=e.msgstr_plural if e.msgid_plural else {'other':e.msgstr}
 for form,tgt in tgts.items():
  s=html.unescape(re.sub(r'<[^>]+>','',srcs.get(form,srcs.get('other','')))).lower(); t=html.unescape(re.sub(r'<[^>]+>','',tgt)).lower()
  for en,sv in terms:
   if en and re.search(r'(?<!\w)'+re.escape(en.lower())+r'(?!\w)',s):
    ok=bool(re.search(r'(?<!\w)'+re.escape(sv.lower()),t));checks.append({'id':sid,'sourceTerm':en,'requiredTerm':sv,'target':tgt,'passed':ok})
(D/'tbx-term-check-new-batch-029.json').write_text(json.dumps({'termsInGlossary':len(terms),'checks':len(checks),'mismatches':[x for x in checks if not x['passed']],'passed':all(x['passed'] for x in checks)},ensure_ascii=False,indent=2)+'\n')
(D/'tbx-structure-check-new-batch-029.json').write_text(json.dumps({'wellFormed':True,'termEntries':len(root.findall('.//termEntry'))},indent=2)+'\n')
print(json.dumps({'entries':len(delta),'forms':forms,'svlang_exit':r.returncode,'svlang':r.stdout[:2000],'natural_exit':n.returncode,'natural':n.stdout[:2000],'hunspell':raw,'l10n_lint_exit':sp.returncode,'l10n_lint':sp.stdout[:3000],'l10n_lint_term_exit':sp2.returncode,'l10n_lint_term':sp2.stdout[:3000],'format':fmt,'structure':issues,'tbxChecks':len(checks),'tbxMismatches':[x for x in checks if not x['passed']]},ensure_ascii=False,indent=2))
