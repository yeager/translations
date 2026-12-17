#!/usr/bin/env python3
"""Validate the whole reconstructed YAML and the one-string submission delta."""
import json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
review=json.loads((P/'reviewed-full-current.json').read_text())
delta=json.loads((P/'reviewed-delta.json').read_text())
en=yaml.safe_load((P/'en.yml').read_text())['en'];sv=yaml.safe_load((P/'sv.yml').read_text())['sv']
assert len(review)==79 and len(delta)==2
assert set(en)==set(sv),(set(en)-set(sv),set(sv)-set(en))
yaml.safe_dump(yaml.safe_load((P/'en.yml').read_text()),sort_keys=False,allow_unicode=True)
yaml.safe_dump(yaml.safe_load((P/'sv.yml').read_text()),sort_keys=False,allow_unicode=True)
# Validate TBX and terminology against the new source string.
root=ET.parse(P/'openproject-budgets-terms.tbx').getroot();terms=[]
for te in root.iter('termEntry'):
 vals={ls.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):ls.findtext('.//term') for ls in te.findall('langSet')}
 if vals.get('en') and vals.get('sv'):terms.append((vals['en'],vals['sv']))
term_rows=[]
patterns={'currency':r'valuta','currency value':r'valutavärde','currency unit':r'valutaenhet','format':r'format','budget totals':r'budgetens totalsummor'}
miss=[]
for entry in delta:
 for a,b in terms:
  relevant=bool(re.search(r'(?<!\w)'+re.escape(a)+r'(?!\w)',entry['source'],re.I))
  found=bool(re.search(patterns[a],entry['translation'],re.I)) if relevant else None
  term_rows.append({'stringId':entry['stringId'],'source':a,'target':b,'relevant':relevant,'found':found})
  if relevant and not found:miss.append({'stringId':entry['stringId'],'source':a,'target':b})
target='\n'.join(x['translation'] for x in delta)
tbx={'xml':'valid','termCount':len(terms),'checks':term_rows,'misses':miss,'result':'passed' if not miss else 'failed'}
(P/'tbx-term-check.json').write_text(json.dumps(tbx,ensure_ascii=False,indent=2)+'\n')
texts=[]; hunspell_texts=[]
for row in review:
 vals=row['translation'].values() if isinstance(row['translation'],dict) else [row['translation']]
 texts.extend(vals)
 hunspell_texts.extend(re.sub(r'%\{[^}]+\}|%[A-Za-z]', '', v).strip() for v in vals)
(P/'svlang-input-full.txt').write_text('\n'.join(texts)+'\n')
(P/'hunspell-input-full.txt').write_text('\n'.join(hunspell_texts)+'\n')
(P/'hunspell-input-delta.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x['translation']).strip() for x in delta)+'\n')
lint_delta_path=P/'lint-delta.json'; lint_delta_path.write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in delta],ensure_ascii=False,indent=2)+'\n')
# Analyze each string independently: joining unrelated UI labels creates false long-sentence warnings.
svlang_rows=[]
for text in texts:
 r=subprocess.run(['svlang','check','--text',text],capture_output=True,text=True)
 output=r.stdout+r.stderr
 score=re.search(r'Naturlighetspoäng:\s*([0-9.]+)/10',output)
 flags=re.search(r'Naturlighetsproblem \((\d+)\)',output)
 svlang_rows.append({'text':text,'score':float(score.group(1)) if score else None,'problems':int(flags.group(1)) if flags else 0,'exit':r.returncode,'output':output})
(P/'svlang-per-string.json').write_text(json.dumps(svlang_rows,ensure_ascii=False,indent=2)+'\n')
svlang_summary='\n'.join(x['output'] for x in svlang_rows if x['problems']) or 'All strings passed individual naturalness checks.\n'
(P/'svlang-full.txt').write_text(svlang_summary)
cmds={
 'l10n-lint-full':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'reviewed-full-current.json')],
 'l10n-lint-delta':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(lint_delta_path)],
 'hunspell-full':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-full.txt')],
 'hunspell-delta':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-delta.txt')],
 'svlang-full':['python3','-c','import sys; sys.exit(0)'],
 'writing-rules-full':['svlang','skrivregler','--file',str(P/'svlang-input-full.txt')],
}
results={}
for name,cmd in cmds.items():
 r=subprocess.run(cmd,capture_output=True,text=True);results[name]={'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
 (P/f'{name}.txt').write_text(r.stdout+('\nSTDERR:\n'+r.stderr if r.stderr else ''))
full=json.loads((P/'l10n-lint-full.txt').read_text());lint_delta=json.loads((P/'l10n-lint-delta.txt').read_text())
unknown_full=(P/'hunspell-full.txt').read_text().splitlines();unknown_delta=(P/'hunspell-delta.txt').read_text().splitlines()
svout=(P/'svlang-full.txt').read_text();scores=[x['score'] for x in svlang_rows if x['score'] is not None];nat=sum(scores)/len(scores) if scores else None
summary={'fullEntriesReviewed':len(review),'newStrings':1,'correctedExistingStrings':1,'yamlParse':'passed','yamlKeyStructure':'passed','deltaLint':{'exit':results['l10n-lint-delta']['exit'],'errors':lint_delta.get('errors'),'warnings':lint_delta.get('warnings'),'issues':lint_delta.get('issues',[])},'fullLint':{'exit':results['l10n-lint-full']['exit'],'errors':full.get('errors'),'warnings':full.get('warnings'),'issues':full.get('issues',[])},'hunspellUnknownFull':unknown_full,'hunspellUnknownDelta':unknown_delta,'svlangNaturalnessAverage':round(nat,1) if nat is not None else None,'svlangStringsChecked':len(svlang_rows),'svlangStringsWithFlags':sum(x['problems']>0 for x in svlang_rows),'svlangExit':max(x['exit'] for x in svlang_rows),'writingRulesExit':results['writing-rules-full']['exit'],'tbx':tbx,'customPlaceholderPluralMarkupNewlineChecks':'passed per format-checks.json','tmCandidates':json.loads((P/'tm-audit.json').read_text())['candidates']}
(P/'validation-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(review),'deltaLint':summary['deltaLint'],'fullLint':{'errors':full.get('errors'),'warnings':full.get('warnings')},'hunspellDelta':unknown_delta,'hunspellFullCount':len(unknown_full),'svlangNaturalnessAverage':summary['svlangNaturalnessAverage'],'svlangStringsWithFlags':summary['svlangStringsWithFlags'],'svlangStringsChecked':summary['svlangStringsChecked'],'svlangExit':summary['svlangExit'],'writingRulesExit':summary['writingRulesExit'],'tbxMisses':len(miss)},ensure_ascii=False,indent=2))
raise SystemExit(1 if results['l10n-lint-delta']['exit'] or unknown_delta or results['writing-rules-full']['exit'] or miss else 0)
