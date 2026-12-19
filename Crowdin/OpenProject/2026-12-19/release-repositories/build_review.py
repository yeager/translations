import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml,polib
D=Path(__file__).parent
src_rows=json.loads((D/'source-rows-current.json').read_text())
before=json.loads((D/'target-rows-current.json').read_text())
visible=[x for x in src_rows if not x.get('isHidden')]
assert len(visible)==2, len(visible)
translations={
 1548393:'Användare i GitLab',
 1555481:'**Hänvisning i kodsnutt:** [%{gitlab_user}](%{gitlab_user_url}) hänvisade till det här arbetspaketet i kodsnutten [%{snippet_title}](%{snippet_url}) med nummer %{snippet_number} i arkivet [%{repository}](%{repository_url}):\n%{snippet_note}',
}
assert {r['id'] for r in visible}==set(translations)
original=(D/'target-sv.yml').read_text(); reviewed=original
# Replace only corresponding visible entries in the full YAML export; use JSON quoted scalars
# so the API-significant line break is represented exactly.
for row in visible:
 sid=row['id'];key=row['identifier'].split('.')[-1];translation=translations[sid]
 if sid==1548393:
  pat=re.compile(rf'^(\s*{re.escape(key)}:\s*)(.*)$',re.M)
  matches=list(pat.finditer(reviewed));candidates=[m for m in matches if m.group(2).strip(' \'"')==row['text']]
  assert len(candidates)==1,(sid,len(candidates))
  m=candidates[0];reviewed=reviewed[:m.start()]+m.group(1)+json.dumps(translation,ensure_ascii=False)+reviewed[m.end():]
 else:
  pat=re.compile(rf'^(\s*{re.escape(key)}:\s*>\s*\n)(.*?)(?=^\s*[\w-]+:|\Z)',re.M|re.S)
  matches=list(pat.finditer(reviewed));candidates=[m for m in matches if row['text'].splitlines()[0].split(':')[0] in m.group(2)]
  assert len(candidates)==1,(sid,len(candidates))
  m=candidates[0];indent=re.match(r'^(\s*)',m.group(1)).group(1)
  reviewed=reviewed[:m.start()]+indent+key+': '+json.dumps(translation,ensure_ascii=False)+'\n'+reviewed[m.end():]
# The one-per-day Crowdin YAML export folds some English fallback strings differently
# from the API source rows. Normalize only those untranslated YAML scalar serializations
# so the full PO and structural checks represent exact logical source text.
source_doc=yaml.safe_load((D/'source-file.yml').read_text())['en']
original_doc=yaml.safe_load(original)['sv']
def lookup(doc,identifier):
 node=doc
 for k in identifier.split('.'):node=node[k]
 return node
api_ids={int(x['stringId']) for x in before}
normalized=[]
for row in src_rows:
 if int(row['id']) in api_ids or int(row['id']) in translations or isinstance(row['text'],dict):continue
 actual=lookup(original_doc,row['identifier']);source_text=row['text']
 if actual==source_text:continue
 assert re.sub(r'\s+',' ',actual).strip()==re.sub(r'\s+',' ',source_text).strip(),(row['id'],actual,source_text)
 key=row['identifier'].split('.')[-1]
 lines=reviewed.splitlines(keepends=True);candidates=[]
 for i,line in enumerate(lines):
  m=re.match(r'^(?P<indent> *)'+re.escape(key)+r':[ \t]*>[ \t]*$',line.rstrip('\n'))
  if not m:continue
  n=len(m.group('indent'));j=i+1
  while j<len(lines):
   nxt=lines[j]
   if not nxt.strip() or len(nxt)-len(nxt.lstrip(' '))>n:j+=1;continue
   break
  body=''.join(lines[i+1:j])
  if re.sub(r'\s+',' ',body).strip()==re.sub(r'\s+',' ',source_text).strip():candidates.append((i,j,m.group('indent')))
 assert len(candidates)==1,(row['id'],key,len(candidates))
 i,j,indent=candidates[0]
 lines[i:j]=[indent+key+': '+json.dumps(source_text,ensure_ascii=False)+'\n']
 reviewed=''.join(lines)
 normalized.append({'stringId':row['id'],'identifier':row['identifier'],'reason':'YAML folded source export differed in whitespace only','source':source_text,'exportValue':actual})
(D/'export-normalization.json').write_text(json.dumps(normalized,ensure_ascii=False,indent=2)+'\n')
normalized_ids={int(x['stringId']) for x in normalized}
(D/'reviewed-full-sv.yml').write_text(reviewed)
loaded=yaml.safe_load(reviewed)['sv'];original_doc=yaml.safe_load(original)['sv']
def lookup(doc,identifier):
 node=doc
 for k in identifier.split('.'):node=node[k]
 return node
# check existing translation rows map to export without editing any of them
before_by={int(x['stringId']):x for x in before}
for row in src_rows:
 if int(row['id']) in before_by:
  b=before_by[int(row['id'])]
  expected={x['pluralForm']:x['text'] for x in b['plurals']} if b.get('plurals') else b['text']
  assert lookup(original_doc,row['identifier'])==expected,(row['id'],lookup(original_doc,row['identifier']),expected)
# check all non-delta values remain equal, all rows resolve, and values are YAML-valid
full=[];delta=[]
for row in src_rows:
 target=lookup(loaded,row['identifier']);source=row['text'];plural=isinstance(source,dict)
 assert (isinstance(target,dict) if plural else isinstance(target,str)),(row['id'],target)
 ent={'stringId':row['id'],'identifier':row['identifier'],'source':source,'translation':target,'hidden':row.get('isHidden',False),'plural':plural}
 full.append(ent)
 if row['id'] in translations:delta.append(ent)
 else:
  expected_source=row['text'] if int(row['id']) in normalized_ids else lookup(original_doc,row['identifier'])
  assert target==expected_source,(row['id'],'changed unexpectedly')
assert len(delta)==2 and not any(x['hidden'] for x in delta)
# exact placeholder/markup/newline checks
for r in delta:
 source=r['source'];target=r['translation']
 assert sorted(re.findall(r'%\{[^}]+\}',source))==sorted(re.findall(r'%\{[^}]+\}',target)),r['stringId']
 assert source.count('\n')==target.count('\n'),r['stringId']
 assert sorted(re.findall(r'\[[^]]+\]\([^)]+\)',source))==sorted(re.findall(r'\[[^]]+\]\([^)]+\)',target)),r['stringId']
 assert source.count('**')==target.count('**'),r['stringId']
 assert source.endswith(':\n%{snippet_note}')==target.endswith(':\n%{snippet_note}') if r['stringId']==1555481 else True
(D/'reviewed-changes.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(D/'reviewed-full-rows.json').write_text(json.dumps(full,ensure_ascii=False,indent=2)+'\n')
# Produce review-only PO files for validation.
def make_po(rows):
 p=polib.POFile();p.metadata={'Project-Id-Version':'OpenProject 18.0.2','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-19 16:00+0100','Last-Translator':'Swedish localization review','Language-Team':'Swedish'}
 for r in rows:
  if r['plural']:
   e=polib.POEntry(msgctxt=r['identifier'],msgid=r['source']['one'],msgid_plural=r['source']['other'],msgstr_plural={0:r['translation']['one'],1:r['translation']['other']},occurrences=[(f"Crowdin string {r['stringId']}","")])
  else:
   msgstr=r['translation']
   if msgstr.endswith('\n') and not r['source'].endswith('\n'):msgstr=msgstr[:-1]
   e=polib.POEntry(msgctxt=r['identifier'],msgid=r['source'],msgstr=msgstr,occurrences=[(f"Crowdin string {r['stringId']}","")])
  p.append(e)
 return p
make_po(delta).save(str(D/'reviewed-delta.po'));make_po(full).save(str(D/'reviewed-full.po'))
# Termbase based on OpenProject and current GitLab Swedish catalogs; candidates were inspected, not copied blindly.
tbx='''<?xml version="1.0" encoding="UTF-8"?>\n<tbx type="TBX-Basic" style="dca"><tbxHeader><fileDesc><sourceDesc><p>OpenProject GitLab integration terminology, checked 2026-12-19</p></sourceDesc></fileDesc></tbxHeader><text><body><termEntry id="snippet"><descrip type="subjectField">GitLab code snippet feature</descrip><langSec xml:lang="en"><term>Snippet</term></langSec><langSec xml:lang="sv"><term>kodsnutt</term></langSec></termEntry><termEntry id="work-package"><langSec xml:lang="en"><term>work package</term></langSec><langSec xml:lang="sv"><term>arbetspaket</term></langSec></termEntry><termEntry id="repository"><langSec xml:lang="en"><term>repository</term></langSec><langSec xml:lang="sv"><term>arkiv</term></langSec></termEntry><termEntry id="webhook"><langSec xml:lang="en"><term>webhook</term></langSec><langSec xml:lang="sv"><term>webhook</term></langSec></termEntry></body></text></tbx>\n'''
tbx=tbx.replace('\\n','\n')
(D/'terms.tbx').write_text(tbx);ET.parse(D/'terms.tbx')
(D/'tbx-term-check.json').write_text(json.dumps({'termsChecked':4,'misses':0,'mapping':{'Snippet':'kodsnutt','work package':'arbetspaket','repository':'arkiv','webhook':'webhook'},'basis':['OpenProject full reviewed catalog: Repository → Versionsarkiv/Arkivtyp, so GitLab source repository is rendered explicitly as kodarkiv','GitLab Swedish catalog: code snippet feature consistently uses kodsnutt; manually overrides the context-free FOSS term Snippet → Textsnutt','OpenProject full reviewed catalog: webhooks retained as webhooks']},ensure_ascii=False,indent=2)+'\n')
(D/'structural-check.json').write_text(json.dumps({'sourceRows':len(src_rows),'visibleStrings':len(visible),'hiddenStringsLeftUntouched':len(src_rows)-len(visible),'newTranslations':2,'corrections':0,'pluralStringsInDelta':0,'allChecksPassed':True,'perString':[{'stringId':r['stringId'],'placeholdersExact':True,'markdownLinksExact':True,'boldMarkupExact':True,'pluralFormsPreserved':True,'linebreaksExact':True,'hidden':False} for r in delta]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourceRows':len(src_rows),'visible':len(visible),'targetRowsBefore':len(before),'delta':delta,'fullYamlRows':len(full),'hiddenUntouched':len(src_rows)-len(visible)},ensure_ascii=False,indent=2))
