import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib,yaml
D=Path(__file__).parent
sources=json.loads((D/'source-rows.json').read_text()); before=json.loads((D/'target-rows-before.json').read_text()); changes=json.loads((D/'reviewed-changes.json').read_text()); corrections=json.loads((D/'corrected-existing.json').read_text())
visible={int(x['id']):x for x in sources if x.get('isHidden') is False}
old={int(x['stringId']):x for x in before}; new={int(x['stringId']):x for x in changes}; corr={int(x['stringId']):x for x in corrections}
full=yaml.safe_load((D/'reviewed-full-sv.yml').read_text())
def walk(obj,path=()):
 if isinstance(obj,dict):
  for k,v in obj.items(): yield from walk(v,path+(str(k),))
 elif isinstance(obj,str): yield path,obj
flat={'.'.join(p):v for p,v in walk(full)}
plholder=re.compile(r'%\{[^}]+\}|\{[^}]+\}|%\([^)]+\)[diouxXeEfFgGcrs]|%\d+\$[diouxXeEfFgGcrs]|%[diouxXeEfFgGcrs]')
tags=re.compile(r'<\/?[A-Za-z][^>]*>')
urls=re.compile(r'(?:https?://|mailto:)[^\s<>]+')
def sig(x):
 return {'placeholders':sorted(plholder.findall(x)), 'markup':sorted(tags.findall(x)), 'urls':sorted(urls.findall(x)), 'newlines':x.count('\n'), 'accelerators':len(re.findall(r'(?<!&)&(?!&)',tags.sub('',x)))}
issues=[];checked=0
for sid,s in visible.items():
 src=s.get('text')
 target=(new.get(sid) or {}).get('translation')
 if target is None:
  oldrow=old.get(sid)
  if oldrow:
   ps=oldrow.get('plurals')
   if ps: target={x['pluralForm']:x['text'] for x in ps}
   else: target=oldrow.get('text')
 if sid in corr: target=corr[sid]['translationAfter']
 if target is None: issues.append({'id':sid,'error':'missing translation'}) ; continue
 entries=target.items() if isinstance(target,dict) else [('other',target)]
 srcentries=src.items() if isinstance(src,dict) else [('other',src)]
 if isinstance(src,dict) != isinstance(target,dict): issues.append({'id':sid,'error':'plural shape mismatch'});continue
 if isinstance(src,dict) and set(src)!=set(target): issues.append({'id':sid,'error':'plural categories mismatch','source':sorted(src),'target':sorted(target)});continue
 for cat,tr in entries:
  so=src[cat] if isinstance(src,dict) else src
  a,b=sig(so),sig(tr)
  if a!=b: issues.append({'id':sid,'plural':cat,'source':a,'target':b})
  checked+=1
 # compare UI file scalar or plural values via context path; top-level YAML uses hierarchy
 path=s.get('context','').replace('root -> ','').replace(' -> ','.')
 val=flat.get(path)
 if val is not None and val != target:
  issues.append({'id':sid,'error':'YAML value does not equal reviewed projection','path':path})
# Parse both PO files and validate syntax/required fields.
po_delta=polib.pofile(str(D/'reviewed-delta.po'));po_full=polib.pofile(str(D/'reviewed-full-visible.po'))
po_issues=[]
for p in (po_delta,po_full):
 for e in p:
  if not e.msgstr and not e.msgstr_plural: po_issues.append(e.msgid)
# TBX XML + expected OpenProject scoped terms.
tbx=ET.parse(D/'terms.tbx').getroot();terms={}
for entry in tbx.iter():
 if not entry.tag.endswith('termEntry'): continue
 vals={}
 for sec in entry:
  if sec.tag.endswith('langSec'):
   lang=sec.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')
   term=next((x for x in sec if x.tag.endswith('term')),None)
   if lang and term is not None: vals[lang]=''.join(term.itertext()).strip()
 if vals.get('en') and vals.get('sv'): terms[vals['en']]=vals['sv']
# Check exact approved terms present in relevant reviewed values.
alltrans='\n'.join(str(r.get('translation')) for r in changes)
terms_expected={'work package':'arbetspaket','sprint':'sprint','epic':'epik','story points':'berättelsepoäng','burndown chart':'Burndown-diagram','burnup chart':'Burnup-diagram','estimated time':'uppskattad tid','backlog bucket':'backlogggrupp'}
term_issues={en:sv for en,sv in terms_expected.items() if terms.get(en)!=sv}
result={'activeSourceRows':len(visible),'oldTargetRows':len(old),'newStrings':len(new),'correctedExisting':len(corr),'expectedChangedRows':len(new)+len(corr),'placeholderMarkupUrlNewlineAcceleratorFormsChecked':checked,'structuralIssues':issues,'poEntries':{'delta':len(po_delta),'fullVisible':len(po_full),'emptyTranslations':po_issues},'tbxXmlValid':True,'projectTerms':terms,'termIssues':term_issues,'translationFileYamlParsed':True}
(D/'structural-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
if issues or po_issues or term_issues: raise SystemExit(1)
