from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
from copy import deepcopy
import json,difflib,subprocess
r=Path(__file__).resolve().parent
p=FluentParser(with_spans=True);ser=FluentSerializer()
def entries(s):
 body=p.parse(s).body
 assert not any(isinstance(x,ast.Junk) for x in body)
 return {x.id.name:x for x in body if isinstance(x,ast.Message)}
def clean(e):
 x=deepcopy(e);x.comment=None
 return ser.serialize_entry(x).strip()
def vars_in(x):
 if isinstance(x,ast.VariableReference):return {x.id.name}
 if isinstance(x,ast.BaseNode):return set().union(*(vars_in(v) for k,v in vars(x).items() if k not in ['span','comment']))
 if isinstance(x,list):return set().union(*(vars_in(v) for v in x))
 return set()
manual=entries((r/'manual.txt').read_text())
out=r/'reviewed/sv';out.mkdir(parents=True,exist_ok=True)
report={};patch=[]
for f in sorted((r/'source/en').glob('*.ftl')):
 name=f.name;en=entries(f.read_text());svtext=(r/'source/sv'/name).read_text();sv=entries(svtext)
 oldtext=svtext
 correction=r/'corrections'/name
 if correction.exists():
  fixes=entries(correction.read_text())
  assert fixes.keys()<=sv.keys(),name
  spans={x.id.name:x for x in p.parse(svtext).body if isinstance(x,ast.Message)}
  for k in sorted(fixes,key=lambda k:spans[k].span.start,reverse=True):
   x=spans[k];svtext=svtext[:x.span.start]+clean(fixes[k])+svtext[x.span.end:]
  sv=entries(svtext)
 if name not in ['taskbar.ftl','start.ftl','shell.ftl','switchers.ftl','quick-settings.ftl','notifications.ftl','osd.ftl','sign-in.ftl','lock.ftl','session.ftl','system.ftl','guard.ftl','capture.ftl','tandem.ftl','prompt.ftl']:
  (out/name).write_text(svtext);continue
 suggestions=entries((r/'suggested'/name).read_text())
 changes={k:manual[k] for k in en if k in manual}
 changes.update(suggestions)
 overrides={'tray-apps':'Appar i systemfältet','widgets-title':'Widgetar','start-night-light-on':'Aktivera nattljus','start-night-light-off':'Inaktivera nattljus'}
 for k,v in overrides.items():
  if k in changes:changes[k]=entries(k+' = '+v)[k]
 if 'gust-search-emoji-insert' in changes:
  changes['gust-search-emoji-insert']=entries('gust-search-emoji-insert = Infoga')['gust-search-emoji-insert']
 for k,e in changes.items():
  assert k in en and k not in sv,(name,k)
  assert vars_in(en[k])==vars_in(e),(name,k,vars_in(en[k]),vars_in(e))
 assert set(en)==set(sv)|set(changes),(name,set(en)-set(sv)-set(changes))
 new=svtext.rstrip()+'\n\n'+'\n'.join(clean(changes[k]) for k in en if k in changes)+'\n'
 assert set(entries(new))==set(en)
 (out/name).write_text(new)
 report[name]={'existing':len(sv),'new':len(changes),'manual':len(set(changes)&manual.keys()),'reused':len(suggestions)}
 old=oldtext
 patch.extend([f'diff --git a/locales/sv/{name} b/locales/sv/{name}\n',*difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=f'a/locales/sv/{name}',tofile=f'b/locales/sv/{name}')])
(r/'roof-sv.patch').write_text(''.join(patch))
(r/'review-summary.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
