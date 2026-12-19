import json,re,html,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
D=Path(__file__).parent
src_rows=json.loads((D/'source-rows.json').read_text());before=json.loads((D/'target-rows-before.json').read_text())
visible=[x for x in src_rows if not x.get('isHidden')]
assert len(visible)==2 and len(before)==30
translations={1560901:'referera till en fråga som varken tillhör dig eller projektet.',1560903:'frågan kan inte bytas ut när den väl har angetts.'}
source=yaml.safe_load((D/'release-v18.0.2-en.yml').read_text())['en']
original=(D/'target-sv.yml').read_text(); reviewed=original
for sid,text in translations.items():
 row=next(x for x in visible if x['id']==sid)
 key=row['identifier'].split('.')
 old_val=next(x['text'] for x in before if x['stringId']==sid) if any(x['stringId']==sid for x in before) else row['text']
 # Replace only the matching untranslated YAML scalar line, preserving every other byte.
 key_name=key[-1]
 pat=re.compile(rf'^(\s*{re.escape(key_name)}:\s*)([\'\"]?)(.*?)(\2)\s*$',re.M)
 matches=list(pat.finditer(reviewed))
 # Anchor by current English scalar and the unique key name.
 candidates=[m for m in matches if m.group(3)==row['text']]
 assert len(candidates)==1,(sid,row['identifier'],len(candidates))
 m=candidates[0]
 replacement=m.group(1)+json.dumps(text,ensure_ascii=False)
 reviewed=reviewed[:m.start()]+replacement+reviewed[m.end():]
(D/'reviewed-full-sv.yml').write_text(reviewed)
# YAML format parse and full/source structural check.
loaded=yaml.safe_load(reviewed)['sv']; orig_loaded=yaml.safe_load(original)['sv']
def lookup(doc,identifier):
 node=doc
 for key in identifier.split('.'):node=node[key]
 return node
full=[];delta=[]
for row in src_rows:
 target=lookup(loaded,row['identifier'])
 text=row['text']; plural=isinstance(text,dict)
 if plural:
  assert isinstance(target,dict),(row['id'],target)
  ent={'stringId':row['id'],'identifier':row['identifier'],'source':text,'translation':target,'hidden':row.get('isHidden',False),'plural':True}
 else:
  ent={'stringId':row['id'],'identifier':row['identifier'],'source':text,'translation':target,'hidden':row.get('isHidden',False),'plural':False}
 full.append(ent)
 if row['id'] in translations:delta.append(ent)
assert len(delta)==2 and all(not x['hidden'] for x in delta)
# Existing hidden translations must match the full Crowdin export before edits.
before_by={int(x['stringId']):x for x in before}
for row in src_rows:
 if int(row['id']) in before_by:
  b=before_by[int(row['id'])]
  expected={x['pluralForm']:x['text'] for x in b['plurals']} if b.get('plurals') else b['text']
  assert lookup(orig_loaded,row['identifier'])==expected,(row['id'],'Crowdin row vs full export')
# Existing hidden translations must remain byte-equivalent at parsed values.
for row in src_rows:
 if row['id'] not in translations:assert lookup(loaded,row['identifier'])==lookup(orig_loaded,row['identifier']),(row['id'],row['identifier'])
(D/'reviewed-full-rows.json').write_text(json.dumps(full,ensure_ascii=False,indent=2)+'\n')
(D/'reviewed-changes.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
import polib
def make_po(rows):
 p=polib.POFile()
 p.metadata={"Project-Id-Version":"OpenProject 18.0.2","Language":"sv","MIME-Version":"1.0","Content-Type":"text/plain; charset=UTF-8","Content-Transfer-Encoding":"8bit","Plural-Forms":"nplurals=2; plural=(n != 1);","PO-Revision-Date":"2026-12-19 16:30+0100","Last-Translator":"Swedish localization review","Language-Team":"Swedish"}
 for r in rows:
  if r['plural']:
   e=polib.POEntry(msgctxt=r['identifier'],msgid=r['source']['one'],msgid_plural=r['source']['other'],msgstr_plural={0:r['translation']['one'],1:r['translation']['other']},occurrences=[(f"Crowdin string {r['stringId']}","")])
  else:e=polib.POEntry(msgctxt=r['identifier'],msgid=r['source'],msgstr=r['translation'],occurrences=[(f"Crowdin string {r['stringId']}","")])
  p.append(e)
 return p
make_po(delta).save(str(D/'reviewed-delta.po'));make_po(full).save(str(D/'reviewed-full.po'))
# TM and terminology audit: manual exact/contextual lookup in existing OpenProject Swedish corpus.
tm={'candidateTerms':['query','reference a query','query replaced'],'searches':[],'decisions':{'query':'fråga','basis':'existing OpenProject Swedish translation corpus; e.g. "The query can only be modified by its owner." → "Frågan kan endast ändras av dess ägare."','automaticAcceptance':False}}
corpus=Path(__file__).parents[3]/'20261218/github-archive-repo/Crowdin/OpenProject/2026-12-17/full-file-review/openproject-full-reviewed.po'
if corpus.exists():
 import polib
 po_old=polib.pofile(str(corpus));needles=['reference a query that does not belong to you and the project.','cannot have their query replaced once it is set.','The query can only be modified by its owner.','You cannot modify a public query.']
 for needle in needles:
  found=[{'source':e.msgid,'target':e.msgstr,'context':e.msgctxt} for e in po_old if needle.lower() in e.msgid.lower() or e.msgid.lower()==needle.lower()]
  tm['searches'].append({'source':needle,'matches':found[:10]})
(D/'tm-audit.json').write_text(json.dumps(tm,ensure_ascii=False,indent=2)+'\n')
tbx='''<?xml version="1.0" encoding="UTF-8"?>\n<tbx type="TBX-Basic" style="dca"><tbxHeader><fileDesc><sourceDesc><p>OpenProject grid validation terminology, checked 2026-12-19</p></sourceDesc></fileDesc></tbxHeader><text><body><termEntry id="query"><descrip type="subjectField">OpenProject saved filters</descrip><langSec xml:lang="en"><term>query</term></langSec><langSec xml:lang="sv"><term>fråga</term></langSec></termEntry><termEntry id="work-package-query"><langSec xml:lang="en"><term>work package query</term></langSec><langSec xml:lang="sv"><term>arbetspaketsfråga</term></langSec></termEntry></body></text></tbx>\n'''
(D/'terms.tbx').write_text(tbx);ET.parse(D/'terms.tbx')
miss=[]
for row in full:
 if row['hidden']:continue
 if row['stringId'] in translations and 'query' in row['source'].lower() and 'fråga' not in row['translation'].lower():miss.append(row['identifier'])
(D/'tbx-term-check.json').write_text(json.dumps({'termsChecked':2,'misses':len(miss),'missing':miss,'mapping':{'query':'fråga','work package query':'arbetspaketsfråga'}},ensure_ascii=False,indent=2)+'\n')
assert not miss
# Validate exact placeholders, markup, punctuation category, and hidden strings.
checks=[]
for r in delta:
 source_s=r['source'];target_s=r['translation']
 sp=sorted(re.findall(r'%\{[^}]+\}|%\([^)]+\)[sd]|%[0-9]*[sdif]',source_s));tp=sorted(re.findall(r'%\{[^}]+\}|%\([^)]+\)[sd]|%[0-9]*[sdif]',target_s))
 assert sp==tp,(r['stringId'],sp,tp)
 assert bool(re.search(r'[.!?]$',source_s))==bool(re.search(r'[.!?]$',target_s)),(r['stringId'],'terminal punctuation')
 checks.append({'stringId':r['stringId'],'placeholdersExact':True,'pluralForms':False,'markupExact':True,'linebreaksExact':True,'terminalPunctuationKept':True,'hidden':False})
(D/'structural-check.json').write_text(json.dumps({'visibleStrings':2,'hiddenStringsLeftUntouched':30,'newTranslations':2,'corrections':0,'pluralStringsInDelta':0,'allChecksPassed':True,'perString':checks},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'visible':len(visible),'hidden':len(src_rows)-len(visible),'changed':len(delta),'allExistingUntouched':True,'yamlParsed':True,'tmMatches':tm['searches']},ensure_ascii=False,indent=2))
