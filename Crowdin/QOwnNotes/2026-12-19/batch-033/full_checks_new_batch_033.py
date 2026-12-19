import json,subprocess,re,html,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path.cwd();p=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-033.po'))
texts=[(e.msgstr if e.msgstr else '') for e in p if e.msgid and e.msgstr]
for e in p:
 if e.msgid and e.msgstr_plural:texts.extend([v for v in e.msgstr_plural.values() if v])
(D/'hunspell-reviewed-full-new-batch-033-input.txt').write_text('\n'.join(texts)+'\n')
raw=subprocess.run(['hunspell','-d','sv_SE','-l','hunspell-reviewed-full-new-batch-033-input.txt'],capture_output=True,text=True,check=True).stdout.splitlines()
(D/'hunspell-reviewed-full-flags-new-batch-033.txt').write_text('\n'.join(raw)+'\n')
prev=set(Path('hunspell-reviewed-full-flags-new-batch-032.txt').read_text().splitlines())
cur=set(raw)
(D/'hunspell-reviewed-full-delta-new-batch-033.json').write_text(json.dumps({'forms':len(texts),'candidateOccurrences':len(raw),'uniqueCandidates':len(cur),'previousUniqueCandidates':len(prev),'newCandidates':sorted(cur-prev),'removedCandidates':sorted(prev-cur),'candidateHandling':'Pre-existing translation spellcheck flags are inherited from the reviewed full catalog; new delta flags are documented separately.'},ensure_ascii=False,indent=2)+'\n')
# Full TBX term inventory validation: parse structure; compare every occurrence in English source to expected Swedish lemma in each full target.
cat=json.load(open('catalog.json'));src={str(x['stringId']):x for x in cat['entries']};terms=[];root=ET.parse('terms.tbx').getroot()
for te in root.findall('.//termEntry'):
 en=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='en']/tig/term");sv=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='sv']/tig/term")
 if en is not None and sv is not None:terms.append((en.text or '',sv.text or ''))
checks=[];seen=set()
for e in p:
 if not e.msgid or not e.msgctxt or not e.msgctxt.startswith('Crowdin:'):continue
 sid=e.msgctxt[8:];s=src.get(sid)
 if not s:continue
 sources=s['source'] if isinstance(s['source'],dict) else {'other':s['source']};targets=e.msgstr_plural if e.msgid_plural else {'other':e.msgstr}
 for form,tgt in targets.items():
  if not tgt:continue
  en_src=sources.get(form,sources.get('other','')).lower();clean=html.unescape(re.sub(r'<[^>]+>','',tgt)).lower()
  for en,sv in terms:
   if en and re.search(r'(?<!\w)'+re.escape(en.lower())+r'(?!\w)',en_src):
    seen.add((en,sv));passed=bool(re.search(r'(?<!\w)'+re.escape(sv.lower()),clean));checks.append({'stringId':sid,'sourceTerm':en,'requiredTerm':sv,'target':tgt,'passed':passed})
(D/'tbx-term-check-reviewed-full-new-batch-033.json').write_text(json.dumps({'termsInGlossary':len(terms),'termPairsEncountered':len(seen),'termsChecked':len(checks),'termMismatches':[x for x in checks if not x['passed']],'passed':all(x['passed'] for x in checks)},ensure_ascii=False,indent=2)+'\n')
# Whole reviewed catalog Swedish language scan (report does not replace per-target review)
p=subprocess.run(['svlang','--json','check','--file','hunspell-reviewed-full-new-batch-033-input.txt'],capture_output=True,text=True,check=False)
(D/'svlang-check-reviewed-full-new-batch-033.json').write_text(p.stdout+'\n')
print(json.dumps({'fullTranslatedForms':len(texts),'hunspellOccurrences':len(raw),'newSpellCandidates':sorted(cur-prev),'tbxChecks':len(checks),'tbxMismatches':sum(not x['passed'] for x in checks),'svlangExit':p.returncode},ensure_ascii=False))
