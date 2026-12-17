#!/usr/bin/env python3
"""Run format, l10n-lint, spelling, Swedish language, and TBX checks."""
import json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent
review=json.loads((P/'reviewed-translations.json').read_text())
source=json.loads((P/'project-before-component.json').read_text())
srcby={x['id']:x for x in source['missingStrings']}
texts=[]
for x in review:
 vals=x['pluralForms'].values() if x.get('pluralForms') else [x['translation']]
 for val in vals:
  texts.append(re.sub(r'[ \t]{2,}', ' ', re.sub(r'\{[^{}]+\}', '', val)).strip())
(P/'hunspell-input.txt').write_text('\n'.join(texts)+'\n')
(P/'svlang-input.txt').write_text('\n'.join(texts)+'\n')
commands={
 'json-format':['python3','-m','json.tool',str(P/'sv-SE-reviewed.json')],
 'l10n-lint-delta':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'reviewed-delta.json')],
 'l10n-lint-full':['l10n-lint','--language','sv','--format','json','--reference',str(P/'en.json'),str(P/'sv-SE-reviewed.json')],
 'hunspell':['hunspell','-d','sv_SE','-p',str(P/'spelling-exceptions.pws'),'-l',str(P/'hunspell-input.txt')],
 'svlang':['svlang','check','--file',str(P/'svlang-input.txt')],
 'writing-rules':['svlang','skrivregler','--file',str(P/'svlang-input.txt')],
}
results={}
for name,cmd in commands.items():
 r=subprocess.run(cmd,capture_output=True,text=True)
 (P/f'{name}.txt').write_text(r.stdout+('\nSTDERR:\n'+r.stderr if r.stderr else ''))
 results[name]={'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
# Validate TBX XML and verify target terms against these strings and same-file usage.
root=ET.parse(P/'vikunja-terms.tbx').getroot();term_rows=[]
for te in root.iter('termEntry'):
 en=sv=None
 for ls in te.findall('langSet'):
  lang=ls.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'); value=ls.findtext('.//term')
  if lang=='en':en=value
  if lang=='sv':sv=value
 if en and sv:term_rows.append((en,sv))
relevant={
 'task':('uppgift',r'uppgift'), 'bucket':('kolumn',r'kolumn'),
 'webhook':('webhook',r'webhook'), 'link share':('länkdelning',r'länkdelning'),
 'owner':('ägare',r'ägare'), 'access':('åtkomst',r'åtkomst'), 'project':('projekt',r'projekt')}
term_checks=[];term_misses=[]
for en,sv in term_rows:
 pat=re.compile(relevant[en][1],re.I);occurred=[]
 for x in review:
  src=x['source'].replace(' | ',' / ')
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',src,re.I):
   vals=x['pluralForms'].values() if x.get('pluralForms') else [x['translation']]
   hit=any(pat.search(v) for v in vals)
   occurred.append({'stringId':x['stringId'],'found':hit})
   if not hit:term_misses.append({'term':en,'target':sv,'stringId':x['stringId']})
 term_checks.append({'source':en,'target':sv,'occurrences':occurred})
tbx={'xml':'valid','termCount':len(term_rows),'checks':term_checks,'misses':term_misses,'result':'passed' if not term_misses else 'failed'}
(P/'tbx-term-check.json').write_text(json.dumps(tbx,ensure_ascii=False,indent=2)+'\n')
# Full catalog JSON parse and custom format comparison, including pipe plural forms.
fmt=json.loads((P/'format-checks.json').read_text())
unknown=[line for line in (P/'hunspell.txt').read_text().splitlines() if line.strip()] if (P/'hunspell.txt').exists() else []
lint_delta=json.loads((P/'l10n-lint-delta.txt').read_text())
lint_full=json.loads((P/'l10n-lint-full.txt').read_text())
natural=re.search(r'Naturlighetspoäng:\s*([0-9.]+)/10',(P/'svlang.txt').read_text())
def _walk(x):
 if isinstance(x,dict):
  for v in x.values():yield from _walk(v)
 else:yield x
full_rules={}
for issue in lint_full.get('issues',[]): full_rules[issue.get('rule')]=full_rules.get(issue.get('rule'),0)+1
svlang_text=(P/'svlang.txt').read_text()
unusual=re.findall(r'«([^»]+)» \(saknas i frekvenslistan\)',svlang_text)
summary={'stringCount':len(review),'sourceCatalogStrings':len(list(_walk(json.loads((P/'en.json').read_text())))),'crowdinFullDownload':'403 Forbidden; source snapshot obtained from upstream GitHub main','deltaL10nLint':{'exit':results['l10n-lint-delta']['exit'],'errors':lint_delta.get('errors'),'warnings':lint_delta.get('warnings'),'issues':lint_delta.get('issues',[])},'fullL10nLint':{'exit':results['l10n-lint-full']['exit'],'errors':lint_full.get('errors'),'warnings':lint_full.get('warnings'),'issuesByRule':full_rules,'note':'This GitHub sv-SE snapshot has 996 entries while live Crowdin has 1,641 translated phrases; missing-catalog errors reflect snapshot lag, not the 28-string delta.'},'jsonParseExit':results['json-format']['exit'],'customFormatChecks':fmt['result'],'hunspellUnknownWords':unknown,'svlangNaturalnessScore':float(natural.group(1)) if natural else None,'svlangFrequencyFlags':unusual,'svlangExit':results['svlang']['exit'],'writingRulesExit':results['writing-rules']['exit'],'tbx':tbx,'outputs':[f'{k}.txt' for k in commands]+['tbx-term-check.json','format-checks.json','tm-audit.json']}
(P/'validation-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ('fullL10nLint','tbx')},ensure_ascii=False,indent=2))
bad=results['json-format']['exit'] or results['l10n-lint-delta']['exit'] or results['hunspell']['exit'] or results['writing-rules']['exit'] or term_misses or unknown or fmt['result']!='passed'
raise SystemExit(1 if bad else 0)
