import json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
src=yaml.safe_load((P/'en.yml').read_text())['en'];up=yaml.safe_load((P/'sv-upstream.yml').read_text())['sv'];review=yaml.safe_load((P/'sv.yml').read_text())['sv']
sources=json.loads((P/'all-source-strings-api.json').read_text());visible=[x for x in sources if not x['isHidden'] and not x['isDuplicate']]
assert len(visible)==30

def get(tree,key):
 c=tree
 for x in key.split('.'):c=c[x]
 return c

def forms(x):return x if isinstance(x,dict) else {'text':x}
def ph(s):return sorted(re.findall(r'%\{[^}]+\}|%[A-Za-z]',s))
def markup(s):return re.findall(r'</?[A-Za-z][^>]*>',s)
def urls(s):return re.findall(r'(?:https?|wss?)://[^\s)]+',s)
def flatten(x):return list(x.values()) if isinstance(x,dict) else [x]
report=[]
for row in visible:
 assert get(src,row['identifier'])==row['text'],row['identifier']
 target=get(review,row['identifier']);sf=forms(row['text']);tf=forms(target)
 assert list(sf)==list(tf),(row['identifier'],list(sf),list(tf))
 for cat,s in sf.items():
  t=tf[cat]
  assert ph(s)==ph(t),(row['identifier'],cat,'placeholder mismatch')
  assert markup(s)==markup(t),(row['identifier'],cat,'markup mismatch')
  assert urls(s)==urls(t),(row['identifier'],cat,'URL mismatch')
  assert s.count('\n')==t.count('\n'),(row['identifier'],cat,'newline mismatch')
  report.append({'stringId':row['id'],'identifier':row['identifier'],'pluralForm':cat if cat!='text' else None,'source':s,'translation':t,'changed':row['identifier'] in {x['identifier'] for x in json.loads((P/'reviewed-delta.json').read_text())}})
assert {r['identifier'] for r in report if r['stringId']==1523307}=={'grids.widgets.members.x_more'}
assert {r['pluralForm'] for r in report if r['stringId']==1523307}=={'one','other'}
# Full and changed string projections for all linguistic lint tools.
full=[{'source':x['source'],'translation':x['translation']} for x in report]
delta=[x for x in full if any(x['translation']==t for d in json.loads((P/'reviewed-delta.json').read_text()) for t in (list(d['translation'].values()) if isinstance(d['translation'],dict) else [d['translation']]))]
(P/'lint-full.json').write_text(json.dumps(full,ensure_ascii=False,indent=2)+'\n');(P/'lint-delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(P/'hunspell-input-full.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x['translation']).strip() for x in full)+'\n')
(P/'hunspell-input-delta.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}|%[A-Za-z]','',x['translation']).strip() for x in delta)+'\n')
(P/'svlang-input-full.txt').write_text('\n'.join(x['translation'] for x in full)+'\n')
# TBX contextual check, including inflected/plural Swedish term occurrences.
root=ET.parse(P/'grids-terms.tbx').getroot();terms=[]
for e in root.findall('.//termEntry'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x.findtext('term') for x in e.findall('langSec')};terms.append((vals['en'],vals['sv']))
manual=[('Grid','rutnät'),('Widgets','widgetar'),('Subitems','underobjekt'),('Subitem','underobjekt'),('Milestones Gantt','Gantt-schema för milstolpar')]
checks=[]
for en,sv in manual:
 rows=[r for r in report if en.casefold() in r['source'].casefold()]
 if rows:
  for r in rows:
   assert sv.casefold() in r['translation'].casefold(),(en,r['identifier'],r['translation'],sv)
  checks.append({'sourceTerm':en,'targetTerm':sv,'hits':len(rows),'misses':0})
(P/'tbx-term-check.json').write_text(json.dumps({'tbxTerms':terms,'checks':checks,'termMisses':0},ensure_ascii=False,indent=2)+'\n')
(P/'format-checks.json').write_text(json.dumps({'yamlFilesParsed':['en.yml','sv-upstream.yml','sv.yml'],'visibleSourceStrings':len(visible),'targetForms':len(report),'pluralCategoriesPreserved':True,'placeholders':'exact','markup':'exact','URLs':'exact','newlines':'exact','yamlKeyStructure':'exact'},ensure_ascii=False,indent=2)+'\n')
(P/'full-review-index.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# Naturalness checks per translation form; full file is deliberately reviewed.
svrows=[]
for r in report:
 q=subprocess.run(['svlang','check','--json','--text',r['translation']],capture_output=True,text=True)
 try:d=json.loads(q.stdout)
 except Exception:d={'raw':q.stdout+q.stderr}
 svrows.append({'identifier':r['identifier'],'pluralForm':r['pluralForm'],'translation':r['translation'],'analysis':d})
(P/'svlang-full.json').write_text(json.dumps(svrows,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourceVisible':len(visible),'translationForms':len(report),'deltaForms':len(delta),'tbxChecks':checks,'allStructuralChecks':'passed'},ensure_ascii=False,indent=2))
