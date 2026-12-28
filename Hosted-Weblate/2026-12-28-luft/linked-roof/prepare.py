from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
from collections import defaultdict,Counter
from copy import deepcopy
import json
root=Path(__file__).resolve().parent
review=root.parent
roof=Path('/tmp/luft-roof/locales')
parser=FluentParser(with_spans=True)
ser=FluentSerializer()
def entries(s):
 body=parser.parse(s).body
 assert not any(isinstance(x,ast.Junk) for x in body)
 return {x.id.name:x for x in body if isinstance(x,ast.Message)}
def signature(e):
 x=deepcopy(e);x.id=ast.Identifier('message');x.comment=None
 return ser.serialize_entry(x)
def render(e,key):
 x=deepcopy(e);x.id=ast.Identifier(key);x.comment=None
 return ser.serialize_entry(x).strip()
index=defaultdict(set)
for f in (review/'original/supplements').glob('*/locales/en/messages.ftl'):
 sv=review/'reviewed/supplements'/f.parts[-4]/'locales/sv/messages.ftl'
 if not sv.exists():continue
 a,b=entries(f.read_text()),entries(sv.read_text())
 for k in a.keys()&b.keys():index[signature(a[k])].add(render(b[k],'message'))
for f in (roof/'en').glob('*.ftl'):
 sf=roof/'sv'/f.name
 a,b=entries(f.read_text()),entries(sf.read_text() if sf.exists() else '')
 for k in a.keys()&b.keys():index[signature(a[k])].add(render(b[k],'message'))
for folder in ['source/en','source/sv','suggested','unresolved']:
 (root/folder).mkdir(parents=True,exist_ok=True)
report={}
for f in sorted((roof/'en').glob('*.ftl')):
 sf=roof/'sv'/f.name;en=f.read_text();sv=sf.read_text() if sf.exists() else ''
 (root/'source/en'/f.name).write_text(en);(root/'source/sv'/f.name).write_text(sv)
 a,b=entries(en),entries(sv);suggest=[];missing=[]
 for k,e in a.items():
  if k in b:continue
  options=index.get(signature(e),set())
  if len(options)==1:
   candidate=entries(next(iter(options)))['message']
   suggest.append(render(candidate,k))
  else:missing.append(render(e,k))
 (root/'suggested'/f.name).write_text('\n'.join(suggest)+'\n' if suggest else '')
 (root/'unresolved'/f.name).write_text('\n'.join(missing)+'\n' if missing else '')
 report[f.name]={'source':len(a),'existing':len(b),'exact_candidates':len(suggest),'unresolved':len(missing)}
(root/'inventory.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
