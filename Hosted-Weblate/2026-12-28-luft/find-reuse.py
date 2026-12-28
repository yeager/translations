from pathlib import Path
from fluent.syntax import FluentParser,ast
from collections import defaultdict,Counter
import json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/luft-source')
parser=FluentParser(with_spans=False)
def read(p):
 if not p.exists():return {}
 return {('-' if isinstance(e,ast.Term) else '')+e.id.name:e for e in parser.parse(p.read_text()).body if isinstance(e,(ast.Message,ast.Term))}
def shape(e):
 return json.dumps([e.value.to_json() if e.value else None,[(a.id.name,a.value.to_json()) for a in e.attributes]],ensure_ascii=False,sort_keys=True)
def references(e):
 def walk(x):
  if isinstance(x,(ast.TermReference,ast.MessageReference)):return True
  if isinstance(x,ast.BaseNode):return any(walk(v) for v in vars(x).values())
  if isinstance(x,list):return any(walk(v) for v in x)
  return False
 return walk(e.value) or any(walk(a.value) for a in e.attributes)
memory=defaultdict(Counter)
catalogs=[]
for f in root.glob('**/locales/en/*.ftl'):
 sv=Path(str(f).replace('/locales/en/','/locales/sv/'))
 en,sw=read(f),read(sv)
 catalogs.append((f,en,sw))
 for k in en.keys()&sw.keys():
  a,b=en[k],sw[k]
  if not references(a) and not references(b):
   memory[shape(a)][shape(b)]+=1
rows=[]
for f,en,sw in catalogs:
 for k in en.keys()-sw.keys():
  a=en[k];m=memory.get(shape(a),{})
  if len(m)==1 and not references(a):
   target,n=next(iter(m.items()))
   rows.append((str(f.relative_to(root)),k,n,shape(a),target))
out=Path(__file__).parent/'reuse-candidates.jsonl'
with out.open('w') as w:
 for path,k,n,en,sv in sorted(rows):w.write(json.dumps({'file':path,'id':k,'matches':n,'source':json.loads(en),'candidate':json.loads(sv)},ensure_ascii=False)+'\n')
print('files',len({r[0] for r in rows}),'unique exact matches',len(rows),'of',sum(len(a.keys()-b.keys()) for _,a,b in catalogs))
print(Counter(r[0].split('/')[0] for r in rows))
