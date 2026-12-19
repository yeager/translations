import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
D=Path(__file__).parent
src=json.loads((D/'source-rows.json').read_text());tr=json.loads((D/'target-rows-before.json').read_text());tmap={str(x['stringId']):x for x in tr}
visible=[x for x in src if not x.get('isHidden') and not x.get('isDuplicate')]
missing=[x for x in visible if str(x['id']) not in tmap]
assert len(visible)==3 and len(missing)==1, (len(visible),len(missing))
row=missing[0]; assert row['id']==1589725 and row['identifier']=='resource_management.user_timeline.no_working_time'
assert row['text']=='No working time in this period'
translation='Ingen arbetstid under den här perioden'
review={'stringId':row['id'],'identifier':row['identifier'],'source':row['text'],'before':None,'translation':translation,'sourceRevision':row['revision'],'context':row.get('context'),'new':True}
(D/'reviewed-changes.json').write_text(json.dumps([review],ensure_ascii=False,indent=2)+'\n')
def po_quote(s):return json.dumps(s,ensure_ascii=False)
def build_po(entries):
 h='msgid ""\nmsgstr ""\n"Project-Id-Version: OpenProject 18.0.2\\n"\n"PO-Revision-Date: 2026-12-19 14:45+0000\\n"\n"Last-Translator: Swedish localization team\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
 out=[h]
 for x,text in entries:
  out.extend(['msgctxt '+po_quote(f"{x['id']} | {x['identifier']}"),'msgid '+po_quote(x['text']),'msgstr '+po_quote(text),''])
 return '\n'.join(out)
(D/'reviewed-delta.po').write_text(build_po([(row,translation)]),encoding='utf-8')
full_entries=[]
for x in visible:
 v=translation if x['id']==row['id'] else tmap[str(x['id'])]['text']
 assert isinstance(x['text'],str) and isinstance(v,str)
 full_entries.append((x,v))
(D/'reviewed-full-visible.po').write_text(build_po(full_entries),encoding='utf-8')
old=(D/'crowdin-sv.yml').read_text(encoding='utf-8'); needle='no_working_time: No working time in this period'
assert old.count(needle)==1,old.count(needle)
new=old.replace(needle,'no_working_time: '+translation,1)
(D/'reviewed-full-sv.yml').write_text(new,encoding='utf-8')
source_yaml=yaml.safe_load((D/'release-en.yml').read_text(encoding='utf-8'))
target_yaml=yaml.safe_load(new)
assert target_yaml['sv']['resource_management']['user_timeline']['no_working_time']==translation
assert source_yaml['en']['resource_management']['user_timeline'].get('no_working_time') is None
# Structural audit across the entire visible source/target projection.
def forms(x):return x if isinstance(x,dict) else {'text':x}
def ph(s):return sorted(re.findall(r'%\{[^}]+\}|%\([^)]+\)[sd]|%[0-9]*[sdif]',s))
def markup(s):return re.findall(r'</?[A-Za-z][^>]*>',s)
def urls(s):return re.findall(r'(?:https?|wss?)://[^\s)]+',s)
def flat(x):return list(x.values()) if isinstance(x,dict) else [x]
struct=[]
for x,v in full_entries:
 sf,tf=forms(x['text']),forms(v);assert list(sf)==list(tf)
 for k,a in sf.items():
  b=tf[k];assert ph(a)==ph(b),(x['identifier'],k,'placeholder')
  assert markup(a)==markup(b),(x['identifier'],k,'markup')
  assert urls(a)==urls(b),(x['identifier'],k,'url')
  assert a.count('\n')==b.count('\n'),(x['identifier'],k,'newline')
  struct.append({'stringId':x['id'],'identifier':x['identifier'],'form':k,'placeholderMatch':True,'markupMatch':True,'urlMatch':True,'newlineCountMatch':True})
# Local contextual TBX: one reviewed term, not inferred as an automatic translation.
tbx='''<?xml version="1.0" encoding="UTF-8"?>\n<tbx type="TBX-Basic" style="dca"><tbxHeader><fileDesc><sourceDesc><p>OpenProject resource management UI terminology, reviewed 2026-12-19</p></sourceDesc></fileDesc></tbxHeader><text><body><termEntry id="working-time"><descrip type="subjectField">Resource management timeline</descrip><langSec xml:lang="en"><term>working time</term></langSec><langSec xml:lang="sv"><term>arbetstid</term></langSec></termEntry></body></text></tbx>\n'''
(D/'terms.tbx').write_text(tbx,encoding='utf-8')
root=ET.parse(D/'terms.tbx').getroot();terms=[]
for e in root.findall('.//termEntry'):
 sec={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x.findtext('term') for x in e.findall('langSec')}
 terms.append((sec.get('en'),sec.get('sv')))
assert len(terms)==1 and terms[0]==('working time','arbetstid') and re.search(r'\barbetstid\b',translation,re.I)
# Capture TM notes based on installed local files and manually checked usages.
tm={'source':'No working time in this period','exactMatches':0,'reviewedSuggestions':[{'source':'Only during working time','target':'Bara under arbetstid','memory':'tools/swedish-tm/sv-kde.tmx','review':'Supports the term arbetstid; not an exact translation, not copied automatically.'},{'source':'Balance working time and break time','target':'Balansera arbetstid och rast','memory':'tools/swedish-tm/sv-gnome.tmx','review':'Confirms established term arbetstid; different context.'}],'decision':'Ingen arbetstid under den här perioden'}
(D/'hunspell-input-full.txt').write_text('\n'.join(v for _,v in full_entries)+'\n',encoding='utf-8')
(D/'tm-audit.json').write_text(json.dumps(tm,ensure_ascii=False,indent=2)+'\n')
(D/'structural-check.json').write_text(json.dumps({'visibleStrings':len(visible),'changedStrings':1,'formsChecked':len(struct),'allChecksPassed':True,'checks':['placeholders','plural category sequence','markup','URLs','line breaks','complete source string mapping'],'yamlSourceParses':True,'yamlReviewedTargetParses':True,'sourceMismatch':{'crowdinStringId':row['id'],'key':row['identifier'],'absentFromReleaseTag':'v18.0.2','currentCrowdinSourceStillActive':True}},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'visible':len(visible),'changed':len(missing),'delta':review,'sourceReleaseKeyPresent':False,'structuralForms':len(struct),'targetYaml':'valid'},ensure_ascii=False,indent=2))
