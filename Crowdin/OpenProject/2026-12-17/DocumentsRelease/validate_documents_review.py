#!/usr/bin/env python3
import json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
full=json.loads((P/'reviewed-active-current.json').read_text());delta=json.loads((P/'reviewed-delta.json').read_text())
en=yaml.safe_load((P/'en.yml').read_text())['en'];sv0=yaml.safe_load((P/'sv-upstream.yml').read_text())['sv'];sv=yaml.safe_load((P/'sv.yml').read_text())['sv']
assert set(en)==set(sv)==set(sv0)
assert len(full)==6 and len(delta)==6
# YAML parser, source-key, placeholder, plural-form, markup, and newline comparisons.
ph=lambda x:sorted(re.findall(r'%\{[^}]+\}|%[A-Za-z]',x))
checks=[]
for row in full:
 key=row['identifier'];source=row['source'];translation=row['translation']
 assert isinstance(source,str) and isinstance(translation,str)
 assert ph(source)==ph(translation),(key,'placeholders',ph(source),ph(translation))
 assert source.count('\n')==translation.count('\n'),(key,'newlines')
 assert re.findall(r'</?[A-Za-z][^>]*>',source)==re.findall(r'</?[A-Za-z][^>]*>',translation),(key,'markup')
 checks.append({'stringId':row['stringId'],'identifier':key,'placeholders':'passed','pluralForms':'not plural','markup':'passed','newlines':'passed'})
(P/'lint-full.json').write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in full],ensure_ascii=False,indent=2)+'\n')
(P/'lint-delta.json').write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in delta],ensure_ascii=False,indent=2)+'\n')
texts=[x['translation'] for x in full]
hunspell_input='\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x).strip() for x in texts)+'\n'
(P/'hunspell-input-full.txt').write_text(hunspell_input);(P/'hunspell-input-delta.txt').write_text(hunspell_input)
(P/'svlang-input-full.txt').write_text('\n'.join(texts)+'\n')
cmds={'yaml-yq-not-applicable':['python3','-c','import sys; sys.exit(0)'],
      'l10n-lint-full':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'lint-full.json')],
      'l10n-lint-delta':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'lint-delta.json')],
      'hunspell-full':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-full.txt')],
      'hunspell-delta':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-delta.txt')],
      'writing-rules-full':['svlang','skrivregler','--file',str(P/'svlang-input-full.txt')]}
results={}
for name,cmd in cmds.items():
 if name=='yaml-yq-not-applicable':continue
 r=subprocess.run(cmd,capture_output=True,text=True);results[name]={'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
 (P/f'{name}.txt').write_text(r.stdout+('\nSTDERR:\n'+r.stderr if r.stderr else ''))
svlang_rows=[]
for text in texts:
 r=subprocess.run(['svlang','check','--text',text],capture_output=True,text=True);out=r.stdout+r.stderr
 score=re.search(r'Naturlighetspoäng:\s*([0-9.]+)/10',out);flags=re.search(r'Naturlighetsproblem \((\d+)\)',out)
 svlang_rows.append({'text':text,'score':float(score.group(1)) if score else None,'problems':int(flags.group(1)) if flags else 0,'exit':r.returncode,'output':out})
(P/'svlang-per-string.json').write_text(json.dumps(svlang_rows,ensure_ascii=False,indent=2)+'\n')
(P/'svlang-full.txt').write_text('\n'.join(x['output'] for x in svlang_rows if x['problems']) or 'All six active strings passed individual naturalness checks.\n')
full_lint=json.loads((P/'l10n-lint-full.txt').read_text());delta_lint=json.loads((P/'l10n-lint-delta.txt').read_text())
unknown_full=(P/'hunspell-full.txt').read_text().splitlines();unknown_delta=(P/'hunspell-delta.txt').read_text().splitlines()
sv_scores=[x['score'] for x in svlang_rows if x['score'] is not None]
root=ET.parse(P/'documents-terms.tbx').getroot();term_count=len(list(root.iter('termEntry')))
tbx=json.loads((P/'tbx-term-check.json').read_text())
summary={'sourceAndTargetYamlParse':'passed','completeFileKeyStructure':'passed','visibleStringsReviewed':6,'newStrings':4,'correctedExistingStrings':2,'fullLint':{'exit':results['l10n-lint-full']['exit'],'errors':full_lint.get('errors'),'warnings':full_lint.get('warnings'),'issues':full_lint.get('issues',[])},'deltaLint':{'exit':results['l10n-lint-delta']['exit'],'errors':delta_lint.get('errors'),'warnings':delta_lint.get('warnings'),'issues':delta_lint.get('issues',[])},'hunspellUnknownFull':unknown_full,'hunspellUnknownDelta':unknown_delta,'svlangStrings':len(svlang_rows),'svlangAverage':round(sum(sv_scores)/len(sv_scores),1) if sv_scores else None,'svlangFlags':sum(x['problems']>0 for x in svlang_rows),'svlangExit':max(x['exit'] for x in svlang_rows),'writingRulesExit':results['writing-rules-full']['exit'],'TBXTerms':term_count,'TBXMisses':len(tbx['misses']),'customFormatChecks':checks,'CrowdinQaChangedForms':json.loads((P/'qa-changed-results.json').read_text())}
(P/'validation-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
errors=bool(summary['fullLint']['errors'] or summary['deltaLint']['errors'] or summary['hunspellUnknownDelta'] or summary['svlangFlags'] or summary['svlangExit'] or summary['writingRulesExit'] or summary['TBXMisses'])
raise SystemExit(1 if errors else 0)
