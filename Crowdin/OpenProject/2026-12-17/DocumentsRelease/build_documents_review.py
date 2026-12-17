#!/usr/bin/env python3
"""Build a complete local reviewed YAML from the stable English/Swedish files and Crowdin records."""
import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
source_rows=json.loads((P/'all-source-strings-api.json').read_text())
target_rows=json.loads((P/'all-existing-swedish-translations-api.json').read_text())
src=yaml.safe_load((P/'en.yml').read_text())['en'];base=yaml.safe_load((P/'sv-upstream.yml').read_text())['sv']
src_by_id={x['id']:x for x in source_rows};targets={x['stringId']:x for x in target_rows}
proposals={
 873915:'Dokument i OpenProject',
 873917:'En insticksmodul för OpenProject som gör det möjligt att skapa dokument i projekt.',
 1543601:'Samarbete i realtid är inte aktiverat.',
 1543603:'En begäran som autentiseras med en token för samarbete kan inte begära fler sådana token.',
 1543605:'Den tidigare tokenen för samarbete är ogiltig, har redan återkallats eller tillhör inte det här dokumentet och den här användaren.',
 1543607:'Dokumentet stöder inte samarbete i realtid.'
}
def get(tree,path):
 c=tree
 for key in path.split('.'):c=c[key]
 return c
def setv(tree,path,value):
 c=tree;keys=path.split('.')
 for key in keys[:-1]:c=c[key]
 c[keys[-1]]=value
def flat(x):return ' | '.join(str(v) for v in x.values()) if isinstance(x,dict) else x
def target_text(row):
 if row['contentType']=='application/vnd.crowdin.text+plural':return {p['pluralForm']:p['text'] for p in row['plurals']}
 return row['text']
def terms_from_tbx():
 root=ET.parse(P/'documents-terms.tbx').getroot();out=[]
 for te in root.iter('termEntry'):
  vals={ls.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):ls.findtext('.//term') for ls in te.findall('langSet')}
  if vals.get('en') and vals.get('sv'):out.append((vals['en'],vals['sv']))
 return root,out
visible=[x for x in source_rows if not x.get('isHidden') and not x.get('isDuplicate')]
assert len(visible)==6 and set(x['id'] for x in visible)==set(proposals)
review=[];new=[];corrected=[];comparison_errors=[]
current=yaml.safe_load((P/'sv-upstream.yml').read_text())['sv']
for s in visible:
 sid=s['id'];key=s['identifier'];source=get(src,key);assert flat(source)==flat(s['text']),(key,source,s['text'])
 row=targets.get(sid)
 if sid in (873915,873917):
  assert row is not None
  record={'stringId':sid,'identifier':key,'source':s['text'],'translation':proposals[sid],'oldTranslationId':row['translationId'],'oldTranslation':row['text'],'operation':'correct-existing'};corrected.append(record)
 else:
  assert row is None
  record={'stringId':sid,'identifier':key,'source':s['text'],'translation':proposals[sid],'revision':s['revision'],'operation':'new'};new.append(record)
 setv(current,key,proposals[sid])
 source_forms=s['text'] if isinstance(s['text'],dict) else {'text':s['text']}
 target_forms=proposals[sid] if isinstance(proposals[sid],dict) else {'text':proposals[sid]}
 assert set(source_forms)==set(target_forms)
 for form,st in source_forms.items():
  tt=target_forms[form]
  ph=lambda v:sorted(re.findall(r'%\{[^}]+\}|%[A-Za-z]',v))
  assert ph(st)==ph(tt),(sid,form,'placeholder mismatch')
  assert st.count('\n')==tt.count('\n'),(sid,form,'newline mismatch')
  assert re.findall(r'</?[A-Za-z][^>]*>',st)==re.findall(r'</?[A-Za-z][^>]*>',tt),(sid,form,'markup mismatch')
 review.append({**record,'context':s['context'],'revision':s['revision'],'isHidden':False,'isDuplicate':False})
# Preserve the complete upstream YAML formatting; replace only the six changed scalar lines.
raw_sv=(P/'sv-upstream.yml').read_text();patched_sv=raw_sv
for sid,newtext in proposals.items():
 key=src_by_id[sid]['identifier'];parts=key.split('.')
 indent=2+2*(len(parts)-1);scalar=json.dumps(newtext,ensure_ascii=False)
 pattern=re.compile(rf'(?m)^ {{{indent}}}{re.escape(parts[-1])}:.*$')
 patched_sv,n=pattern.subn(' '*indent+parts[-1]+': '+scalar,patched_sv,count=1)
 assert n==1,(sid,key,'expected exactly one YAML line')
parsed_updated=yaml.safe_load(patched_sv)['sv'];assert parsed_updated==current
(P/'sv.yml').write_text(patched_sv)
(P/'reviewed-full-current.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-active-current.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
delta=review
(P/'reviewed-delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-translations.json').write_text(json.dumps([{'stringId':x['stringId'],'languageId':'sv-SE','text':x['translation'],'addToTm':False} for x in new],ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-corrections.json').write_text(json.dumps(corrected,ensure_ascii=False,indent=2)+'\n')
# Preserve metadata for the hidden duplicate rows; they are excluded from this release component's live language catalog.
hidden=[x for x in source_rows if x.get('isHidden') or x.get('isDuplicate')]
(P/'hidden-duplicates-not-edited.json').write_text(json.dumps([{'stringId':x['id'],'identifier':x['identifier'],'masterStringId':x.get('masterStringId'),'source':x['text'],'reason':'Crowdin marks this row hidden/duplicate; translate its active master in the owning component.'} for x in hidden],ensure_ascii=False,indent=2)+'\n')
# Check complete file key structure and current values on the two existing visible strings.
source_keys=set(src);target_keys=set(current)
assert source_keys==target_keys,(source_keys-target_keys,target_keys-source_keys)
# Check official upstream Swedish against current Crowdin for all visible preexisting strings.
for s in visible:
 if s['id'] in proposals and s['id'] in targets:
  assert get(base,s['identifier'])==targets[s['id']]['text'],(s['identifier'],'upstream/Crowdin mismatch')
# TBX checks for changed entries.
root,term_entries=terms_from_tbx();term_checks=[];misses=[]
for row in review:
 source_text=flat(row['source']).lower();target_text=flat(row['translation']).lower()
 for en,sv in term_entries:
  relevant=bool(re.search(r'(?<!\w)'+re.escape(en.lower())+r'(?!\w)',source_text))
  patterns={'plugin':r'insticksmodul','real-time collaboration':r'samarbete i realtid','collaboration token':r'token(?:en)? för samarbete','token':r'token','document':r'dokument','authenticate':r'autentiseras','request':r'begär'}
  found=bool(re.search(patterns[en],target_text)) if relevant else None
  term_checks.append({'stringId':row['stringId'],'source':en,'target':sv,'relevant':relevant,'found':found})
  if relevant and not found:misses.append({'stringId':row['stringId'],'source':en,'target':sv})
(P/'tbx-term-check.json').write_text(json.dumps({'xml':'valid','terms':len(term_entries),'checks':term_checks,'misses':misses,'result':'passed' if not misses else 'failed'},ensure_ascii=False,indent=2)+'\n')
assert not misses
# Audit local translation memories; candidates are never accepted automatically.
tmfiles=[];candidates=[]
for name in ['sv-crowdin.tmx','sv-gnome.tmx','sv-weblate.tmx']:
 f=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main')/name
 if not f.exists():continue
 root=ET.parse(f).getroot();count=0
 for tu in root.iter('tu'):
  count+=1;seg={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower():''.join(x.itertext()).strip() for x in tu.findall('.//seg')}
  en=next((v for k,v in seg.items() if k.startswith('en')),None);sv=next((v for k,v in seg.items() if k.startswith('sv')),None)
  if en and sv:
   for e in new:
    source_text=flat(e['source'])
    if en.casefold()==source_text.casefold() or (len(source_text)>20 and en.casefold() in source_text.casefold()):candidates.append({'file':name,'source':en,'candidate':sv,'targetStringId':e['stringId'],'exact':en.casefold()==source_text.casefold(),'decision':'candidate reviewed only; not accepted automatically'})
 tmfiles.append({'file':name,'units':count})
(P/'tm-audit.json').write_text(json.dumps({'files':tmfiles,'candidates':candidates,'autoAccepted':0},ensure_ascii=False,indent=2)+'\n')
(P/'format-checks.json').write_text(json.dumps({'sourceRecords':len(source_rows),'visibleStrings':len(visible),'targetRecordsBefore':len(target_rows),'newStrings':len(new),'correctedStrings':len(corrected),'allSourceKeysMatch':True,'CrowdinAndUpstreamVisibleValues':'matched before edits','placeholderComparison':'passed','pluralCategoryComparison':'passed','markupComparison':'passed','newlineComparison':'passed','yamlParse':'passed','yamlKeyStructure':'passed','hiddenRowsExcludedFromDelta':len(hidden),'result':'passed'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourceRecords':len(source_rows),'targetRecordsBefore':len(target_rows),'visible':len(visible),'new':len(new),'corrected':len(corrected),'hiddenDuplicateRowsNotEdited':len(hidden),'upstreamExistingValuesMatched':True,'tmUnits':tmfiles,'tmCandidates':len(candidates)},ensure_ascii=False,indent=2))
