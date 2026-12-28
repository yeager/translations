from pathlib import Path
from collections import Counter
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
def read(s):
 body=FluentParser().parse(s).body
 assert not any(isinstance(e,ast.Junk) for e in body),[e.content for e in body if isinstance(e,ast.Junk)]
 return {e.id.name:e for e in body if isinstance(e,(ast.Message,ast.Term))}
def sig(e):
 c=Counter()
 def walk(x):
  if isinstance(x,ast.VariableReference):c['var:'+x.id.name]+=1
  if isinstance(x,ast.SelectExpression):
   for v in x.variants:c['variant:'+str(getattr(v.key,'name',getattr(v.key,'value','')))]+=1
  if isinstance(x,ast.BaseNode):
   for k,v in vars(x).items():
    if k!='span':walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(e.value)
 for a in e.attributes:walk(a.value)
 return c
a=read((p/'en.ftl').read_text())
b=read('\n'.join(f.read_text() for f in sorted(p.glob('part-*.ftl'))))
assert set(b)==set(list(a)[:len(b)]),(set(list(a)[:len(b)])-set(b),set(b)-set(list(a)[:len(b)]))
for k in b:assert sig(a[k])==sig(b[k]),(k,sig(a[k]),sig(b[k]))
print('Verified',len(b),'of',len(a))
