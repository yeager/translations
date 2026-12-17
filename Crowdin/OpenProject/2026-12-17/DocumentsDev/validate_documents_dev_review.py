#!/usr/bin/env python3
import json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
source_rows=json.loads((P/'all-source-strings-api.json').read_text())
target_rows=json.loads((P/'all-existing-swedish-translations-api.json').read_text())
delta=json.loads((P/'reviewed-delta.json').read_text())
src=yaml.safe_load((P/'en.yml').read_text())['en'];sv=yaml.safe_load((P/'sv.yml').read_text())['sv']
targets={x['stringId']:x for x in target_rows};changed_by_id={x['stringId']:x for x in delta}
def text_for(r):
 return {x['pluralForm']:x['text'] for x in r['plurals']} if r['contentType']=='application/vnd.crowdin.text+plural' else r['text']
def flat(x):return list(x.values()) if isinstance(x,dict) else [x]
def get(tree,path):
 c=tree
 for k in path.split('.'):c=c[k]
 return c
visible=[x for x in source_rows if not x.get('isHidden') and not x.get('isDuplicate')]
assert len(visible)==88 and len(delta)==29
assert set(src)==set(sv)
# Every visible source ID maps to an exact source value in the official complete YAML.
for row in visible:
 assert get(src,row['identifier'])==row['text'],row['identifier']
# Full current translation file and reviewed delta; exact source and target forms checked.
full=[];format_rows=[]
placeholder=lambda v:sorted(re.findall(r'%\{[^}]+\}|%[A-Za-z]',v))
markup=lambda v:re.findall(r'</?[A-Za-z][^>]*>',v)
md_links=lambda v:re.findall(r'\]\(([^)]+)\)',v)
code_values=lambda v:re.findall(r'(?<![A-Za-z0-9_])(?:https?://\S+|wss?://\S+|%\{[^}]+\}|#[0-9A-Fa-f]{3,8})(?![A-Za-z0-9_])',v)
for row in visible:
 s=row['text']; c=changed_by_id.get(row['id']); t=c['translation'] if c else text_for(targets[row['id']])
 source_forms=s if isinstance(s,dict) else {'text':s};target_forms=t if isinstance(t,dict) else {'text':t}
 assert set(source_forms)==set(target_forms),(row['identifier'],set(source_forms),set(target_forms))
 for form,st in source_forms.items():
  tt=target_forms[form]
  assert placeholder(st)==placeholder(tt),(row['identifier'],form,'placeholder mismatch',placeholder(st),placeholder(tt))
  assert st.count('\n')==tt.count('\n'),(row['identifier'],form,'newline mismatch',st.count('\n'),tt.count('\n'))
  assert markup(st)==markup(tt),(row['identifier'],form,'markup mismatch')
  assert md_links(st)==md_links(tt),(row['identifier'],form,'markdown link mismatch',md_links(st),md_links(tt))
  if re.search(r'\b(?:ws|wss|https?)://',st):
   assert re.findall(r'(?:ws|wss|https?)://[^\s)]+',st)==re.findall(r'(?:ws|wss|https?)://[^\s)]+',tt),(row['identifier'],'url mismatch')
  full.append({'source':st,'translation':tt,'identifier':row['identifier'],'form':form})
  format_rows.append({'stringId':row['id'],'identifier':row['identifier'],'form':form,'placeholders':'passed','pluralForms':'matched','markup':'passed','markdownLinks':'passed','newlines':'passed','technicalUrls':'preserved'})
(P/'lint-full.json').write_text(json.dumps([{'source':x['source'],'translation':x['translation']} for x in full],ensure_ascii=False,indent=2)+'\n')
delta_forms=[]
for row in delta:
 sf=row['source'] if isinstance(row['source'],dict) else {'text':row['source']};tf=row['translation'] if isinstance(row['translation'],dict) else {'text':row['translation']}
 for form,st in sf.items():delta_forms.append({'source':st,'translation':tf[form]})
(P/'lint-delta.json').write_text(json.dumps(delta_forms,ensure_ascii=False,indent=2)+'\n')
hunspell_input='\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x['translation']).strip() for x in full)+'\n'
(P/'hunspell-input-full.txt').write_text(hunspell_input)
(P/'hunspell-input-delta.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x['translation']).strip() for x in delta_forms)+'\n')
(P/'svlang-input-full.txt').write_text('\n'.join(x['translation'] for x in full)+'\n')
cmds={'l10n-lint-full':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'lint-full.json')],
'l10n-lint-delta':['l10n-lint','--language','sv','--format','json','--json-format','entries',str(P/'lint-delta.json')],
'hunspell-full':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-full.txt')],
'hunspell-delta':['hunspell','-d','sv_SE','-l',str(P/'hunspell-input-delta.txt')],
'writing-rules-full':['svlang','skrivregler','--file',str(P/'svlang-input-full.txt')]}
results={}
for name,cmd in cmds.items():
 r=subprocess.run(cmd,capture_output=True,text=True);results[name]={'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
 (P/f'{name}.txt').write_text(r.stdout+('\nSTDERR:\n'+r.stderr if r.stderr else ''))
svlang=[]
for entry in full:
 r=subprocess.run(['svlang','check','--text',entry['translation']],capture_output=True,text=True);out=r.stdout+r.stderr
 score=re.search(r'Naturlighetspoäng:\s*([0-9.]+)/10',out);flags=re.search(r'Naturlighetsproblem \((\d+)\)',out)
 svlang.append({'identifier':entry['identifier'],'form':entry['form'],'text':entry['translation'],'score':float(score.group(1)) if score else None,'problems':int(flags.group(1)) if flags else 0,'exit':r.returncode,'output':out})
(P/'svlang-per-string.json').write_text(json.dumps(svlang,ensure_ascii=False,indent=2)+'\n')
(P/'svlang-full.txt').write_text('\n'.join(x['output'] for x in svlang if x['problems']) or 'All full-file strings passed individual naturalness checks.\n')
# TBX audit of applicable terms for changed source/translation forms.
root=ET.parse(P/'documents-terms.tbx').getroot();terms=[]
for entry in root.iter('termEntry'):
 en=svterm=None
 for lang in entry.findall('langSet'):
  term=lang.findtext('.//term')
  if lang.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')=='en':en=term
  if lang.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv':svterm=term
 if en and svterm:terms.append((en,svterm))
patterns={'plugin':r'insticksmodul','real-time collaboration':r'samarbete i realtid','collaboration token':r'token för samarbete','token':r'token(?:en)?','document':r'dokument','authenticate':r'autentiseras','request':r'begär','Hocuspocus':r'Hocuspocus','WebSocket':r'WebSocket','BlockNote':r'BlockNote'}
term_checks=[];misses=[]
for row in delta:
 source=' '.join(flat(row['source'])).lower();target=' '.join(flat(row['translation']))
 for en,svterm in terms:
  low=en.lower();relevant=(re.search(r'(?<!\w)'+re.escape(low)+r'(?!\w)',source) is not None)
  if low=='real-time collaboration' and 'real-time' in source and 'collaboration' in source:relevant=True
  if low=='collaboration token' and 'collaboration token' in source:relevant=True
  pat=patterns.get(en,r'(?<!\w)'+re.escape(svterm)+r'(?!\w)')
  found=bool(re.search(pat,target,re.I)) if relevant else None
  term_checks.append({'identifier':row['identifier'],'sourceTerm':en,'requiredTarget':svterm,'relevant':relevant,'found':found})
  if relevant and not found:misses.append({'identifier':row['identifier'],'term':en,'required':svterm})
(P/'tbx-term-check.json').write_text(json.dumps({'termCount':len(terms),'checks':term_checks,'misses':misses,'result':'passed' if not misses else 'failed'},ensure_ascii=False,indent=2)+'\n')
# TM candidates reviewed manually, never applied automatically.
tmfiles=[];tm_candidates=[]
for name in ['sv-crowdin.tmx','sv-gnome.tmx','sv-weblate.tmx']:
 f=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main')/name
 if not f.exists():continue
 doc=ET.parse(f).getroot();count=0
 for tu in doc.iter('tu'):
  count+=1;seg={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower():''.join(x.itertext()).strip() for x in tu.findall('.//seg')}
  en=next((v for k,v in seg.items() if k.startswith('en')),None);sv=next((v for k,v in seg.items() if k.startswith('sv')),None)
  if en and sv:
   for row in delta:
    source_text=' '.join(flat(row['source']))
    if en.casefold()==source_text.casefold():tm_candidates.append({'file':name,'target':row['identifier'],'source':en,'candidate':sv,'exact':True,'decision':'manual review required; not automatically accepted'})
 tmfiles.append({'file':name,'units':count})
(P/'tm-audit.json').write_text(json.dumps({'files':tmfiles,'candidates':tm_candidates,'autoAccepted':0},ensure_ascii=False,indent=2)+'\n')
# Validation summary. Hunspell and language naturalness are documented for review, not suppressed.
lint_full=json.loads((P/'l10n-lint-full.txt').read_text());lint_delta=json.loads((P/'l10n-lint-delta.txt').read_text())
unknown_full=(P/'hunspell-full.txt').read_text().splitlines();unknown_delta=(P/'hunspell-delta.txt').read_text().splitlines()
scores=[x['score'] for x in svlang if x['score'] is not None]
summary={'visibleStrings':len(visible),'visibleForms':len(full),'newStrings':sum(x['operation']=='new' for x in delta),'correctedExistingStrings':sum(x['operation']=='correct-existing' for x in delta),'changedForms':len(delta_forms),'yamlParseAndKeyStructure':'passed','placeholderPluralMarkupLinkAndNewlineChecks':'passed','l10nLintFull':{'exit':results['l10n-lint-full']['exit'],'errors':lint_full.get('errors'),'warnings':lint_full.get('warnings'),'issues':lint_full.get('issues',[])},'l10nLintDelta':{'exit':results['l10n-lint-delta']['exit'],'errors':lint_delta.get('errors'),'warnings':lint_delta.get('warnings'),'issues':lint_delta.get('issues',[])},'hunspellUnknownFull':unknown_full,'hunspellUnknownDelta':unknown_delta,'svlangForms':len(svlang),'svlangMean':round(sum(scores)/len(scores),1) if scores else None,'svlangFlags':sum(x['problems']>0 for x in svlang),'svlangExit':max(x['exit'] for x in svlang),'writingRulesExit':results['writing-rules-full']['exit'],'tbxTerms':len(terms),'tbxMisses':len(misses),'tmFiles':tmfiles,'tmCandidates':len(tm_candidates),'tmAutoAccepted':0,'formatChecks':format_rows}
(P/'validation-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
# Real lint errors, missing terms, syntax/format mismatches, or writing-rule failures block submission.
fail=bool(lint_full.get('errors') or lint_delta.get('errors') or misses or summary['svlangExit'] or results['writing-rules-full']['exit'])
raise SystemExit(1 if fail else 0)
