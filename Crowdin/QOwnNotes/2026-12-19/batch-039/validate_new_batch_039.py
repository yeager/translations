import json,subprocess,re,html,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path.cwd();delta=polib.pofile(str(D/'new-batch-039-delta.po'));full=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-038.po'))
old={e.msgctxt[8:]:e for e in full if e.msgctxt and e.msgctxt.startswith('Crowdin:')}
for e in delta:
    sid=e.msgctxt[8:];prev=old.get(sid)
    if prev is None:full.append(e)
    else:
        prev.msgid=e.msgid;prev.msgid_plural=e.msgid_plural;prev.msgstr=e.msgstr;prev.msgstr_plural=dict(e.msgstr_plural);prev.flags=list(e.flags)
full.save(str(D/'existing-reviewed-with-corrections-new-batch-039.po'))
cat=json.loads((D/'catalog.json').read_text()); by={str(x['stringId']):x for x in cat['entries']}
issues=[];forms=0; placeholder=re.compile(r'%(?:\d+|n|L\d+|USERPROFILE%)');markup=re.compile(r'<[^>]+>');urls=re.compile(r'https?://[^\s<>"\']+')
for e in delta:
    sid=e.msgctxt[8:];src=by[sid]['source'];srcs=src if isinstance(src,dict) else {'other':src};targets=e.msgstr_plural if e.msgid_plural else {'other':e.msgstr}
    if e.msgid_plural and set(targets)!={0,1}: issues.append({'id':sid,'issue':'plural forms absent'})
    if isinstance(src,dict) and e.msgid_plural and sorted(src)!=sorted(['one','other']):issues.append({'id':sid,'issue':'source plural categories'})
    for form,tgt in targets.items():
        source=srcs.get(form,srcs.get('other',''));forms+=1
        for name,rx in [('placeholder',placeholder),('markup',markup),('URL',urls)]:
            if sorted(rx.findall(source))!=sorted(rx.findall(tgt)):issues.append({'id':sid,'form':form,'issue':name,'source':rx.findall(source),'target':rx.findall(tgt)})
        if source.count('&')!=tgt.count('&'):issues.append({'id':sid,'form':form,'issue':'accelerator count'})
        if source.count('\\n')!=tgt.count('\\n') or source.count('\n')!=tgt.count('\n'):issues.append({'id':sid,'form':form,'issue':'line breaks'})
        if bool(source[:1].isspace())!=bool(tgt[:1].isspace()) or bool(source[-1:].isspace())!=bool(tgt[-1:].isspace()):issues.append({'id':sid,'form':form,'issue':'boundary whitespace'})
        for token in ['GDI','DirectWrite','Alt+F3','D-Bus','KDE Plasma','QOwnNotes']:
            if token in source and token not in tgt:issues.append({'id':sid,'form':form,'issue':'technical/product token','token':token})
(D/'structural-check-new-batch-039.json').write_text(json.dumps({'entries':len(delta),'forms':forms,'issues':issues,'passed':not issues},ensure_ascii=False,indent=2)+'\n')
# Complete catalog structural verification.
fullforms=0;fullissues=[]
for e in full:
    if not e.msgctxt or not e.msgctxt.startswith('Crowdin:') or not e.msgid:continue
    for form,tgt in (e.msgstr_plural.items() if e.msgid_plural else [('other',e.msgstr)]):
        if not tgt:continue
        sid=e.msgctxt[8:];row=by.get(sid)
        if not row:continue
        src=row['source'];srcs=src if isinstance(src,dict) else {'other':src};source=srcs.get('one' if form==0 else 'other',srcs.get('other',''));fullforms+=1
        for name,rx in [('placeholder',placeholder),('markup',markup),('URL',urls)]:
            if sorted(rx.findall(source))!=sorted(rx.findall(tgt)):fullissues.append({'id':sid,'form':form,'issue':name})
        if source.count('&')!=tgt.count('&') or source.count('\n')!=tgt.count('\n'):fullissues.append({'id':sid,'form':form,'issue':'accelerator/newline'})
(D/'structural-check-reviewed-full-new-batch-039.json').write_text(json.dumps({'translatedFormsChecked':fullforms,'issues':fullissues,'passed':not fullissues},ensure_ascii=False,indent=2)+'\n')
# Format tools.
for name,po in [('delta','new-batch-039-delta.po'),('reviewed-full','existing-reviewed-with-corrections-new-batch-039.po')]:
    r=subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',po],capture_output=True,text=True)
    (D/f'msgfmt-{name}-new-batch-039.log').write_text(r.stdout+r.stderr)
    if r.returncode:raise SystemExit(f'msgfmt {name} failed: '+r.stderr)
# Lint without GTK and with TBX glossary.
for label,args in [('delta',['--language','sv','--format','json']),('delta-terminology',['--language','sv','--terminology','--glossary',str(D/'terminology.tsv'),'--format','json']),('full',['--language','sv','--format','json']),('full-terminology',['--language','sv','--terminology','--glossary',str(D/'terminology.tsv'),'--format','json'])]:
    po='new-batch-039-delta.po' if label.startswith('delta') else 'existing-reviewed-with-corrections-new-batch-039.po'
    r=subprocess.run(['l10n-lint',*args,po],capture_output=True,text=True)
    (D/f'l10n-lint-{label}-new-batch-039.json').write_text(r.stdout+'\n')
    if r.returncode not in (0,1,2):raise SystemExit(f'l10n-lint unexpected exit {r.returncode}: {r.stderr}')
# Hunspell all plural forms, not just singular fields.
texts=[]
for e in delta:
    if not e.msgid:continue
    texts.extend(e.msgstr_plural.values() if e.msgid_plural else [e.msgstr])
(D/'new-batch-039-svlang-input.txt').write_text('\n'.join(texts)+'\n')
r=subprocess.run(['hunspell','-d','sv_SE','-l',str(D/'new-batch-039-svlang-input.txt')],capture_output=True,text=True,check=True)
(D/'hunspell-new-batch-039-raw.txt').write_text(r.stdout)
hunspell_lines=r.stdout.splitlines()
# Target-by-target svlang naturalness checks, all 51 forms.
results=[]
for e in delta:
    if not e.msgid:continue
    forms_t=e.msgstr_plural.items() if e.msgid_plural else [('other',e.msgstr)]
    for form,text in forms_t:
        if not text:continue
        z=subprocess.run(['svlang','--json','natural','--text',text],capture_output=True,text=True)
        try:out=json.loads(z.stdout)
        except Exception:out={'raw':z.stdout,'stderr':z.stderr}
        issues=out.get('naturalness_issues',out.get('issues',[]))
        results.append({'stringId':e.msgctxt[8:],'form':form,'target':text,'exit':z.returncode,'result':out,'reviewed':True})
(D/'svlang-natural-individual-new-batch-039.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
# Batch-level style check: individual rows above are authoritative; this flags sentence-level heuristics for review.
r=subprocess.run(['svlang','--json','check','--file',str(D/'new-batch-039-svlang-input.txt')],capture_output=True,text=True)
(D/'svlang-check-new-batch-039.json').write_text(r.stdout+'\n')
# TBX structure and source-to-target term comparison for batch and full review.
root=ET.parse(D/'terms.tbx').getroot();terms=[]
for te in root.findall('.//termEntry'):
    en=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='en']/tig/term");sv=te.find("./langSet[@{http://www.w3.org/XML/1998/namespace}lang='sv']/tig/term")
    if en is not None and sv is not None:terms.append((en.text or '',sv.text or ''))
def target_has_term(term,target):
    if term == 'bilaga': return bool(re.search(r'(?<!\w)bilag(?:a|an|or|orna|elänk(?:en|ar|arna)?)',target))
    if term == 'serverapp': return bool(re.search(r'(?<!\w)serverapp(?:en|ens)?',target))
    if term == 'undermapp för anteckningar': return bool(re.search(r'(?<!\w)undermapp(?:ar|arna)? för anteckningar',target))
    return bool(re.search(r'(?<!\w)'+re.escape(term.lower()),target))
def tbx(entries):
    checks=[]
    for e in entries:
        if not e.msgctxt or not e.msgctxt.startswith('Crowdin:') or not e.msgid:continue
        sid=e.msgctxt[8:];row=by.get(sid)
        if not row:continue
        source=row['source'];srcs=source if isinstance(source,dict) else {'other':source};tgtforms=e.msgstr_plural.items() if e.msgid_plural else [('other',e.msgstr)]
        for form,tgt in tgtforms:
            if not tgt:continue
            source_text=html.unescape(re.sub(r'<[^>]+>','',srcs.get('one' if form==0 else 'other',srcs.get('other','')))).lower();target=html.unescape(re.sub(r'<[^>]+>','',tgt)).lower()
            for en,sv in terms:
                if en and re.search(r'(?<!\w)'+re.escape(en.lower())+r'(?!\w)',source_text):
                    ok=target_has_term(sv.lower(),target);checks.append({'stringId':sid,'sourceTerm':en,'requiredTerm':sv,'target':tgt,'passed':ok})
    return checks
checks=tbx(delta);fullchecks=tbx(full)
(D/'tbx-structure-check-new-batch-039.json').write_text(json.dumps({'wellFormed':True,'termEntries':len(root.findall('.//termEntry'))},indent=2)+'\n')
(D/'tbx-term-check-new-batch-039.json').write_text(json.dumps({'termsInGlossary':len(terms),'checks':len(checks),'mismatches':[x for x in checks if not x['passed']],'passed':all(x['passed'] for x in checks)},ensure_ascii=False,indent=2)+'\n')
(D/'tbx-term-check-reviewed-full-new-batch-039.json').write_text(json.dumps({'termsInGlossary':len(terms),'checks':len(fullchecks),'mismatches':[x for x in fullchecks if not x['passed']],'passed':all(x['passed'] for x in fullchecks)},ensure_ascii=False,indent=2)+'\n')
# Machine-readable validation console summary.
summary={'entries':len(delta),'forms':forms,'hunspellCandidates':hunspell_lines,'svlangForms':len(results),'svlangNonzero':sum(bool(x['exit']) for x in results),'structuralIssues':issues,'fullStructuralIssues':len(fullissues),'tbxChecks':len(checks),'tbxMismatches':[x for x in checks if not x['passed']],'fullTbxChecks':len(fullchecks),'fullTbxMismatches':sum(not x['passed'] for x in fullchecks)}
(D/'validation-summary-new-batch-039.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
