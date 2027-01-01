from pathlib import Path
import gzip,json,re
from fluent.syntax import FluentParser,ast
root=Path(__file__).resolve().parent;p=FluentParser()
def render(n):
 if isinstance(n,ast.TextElement):return n.value
 if isinstance(n,ast.Pattern):return ''.join(map(render,n.elements))
 if isinstance(n,ast.Placeable):return render(n.expression)
 if isinstance(n,ast.SelectExpression):return ' | '.join(render(v.value) for v in n.variants)
 if isinstance(n,(ast.VariableReference,ast.MessageReference,ast.TermReference)):return 'X'
 if isinstance(n,(ast.StringLiteral,ast.NumberLiteral)):return n.value
 return 'X'
rows=json.load(gzip.open(root/'catalog.json.gz','rt',encoding='utf-8'));lines=[]
for r in rows:
 body=p.parse(r['key']+' '+(r['target'] or '')).body
 for n in body:
  if isinstance(n,(ast.Message,ast.Term)):
   parts=([render(n.value)] if n.value else [])+[render(a.value) for a in n.attributes]
   text=re.sub(r'\s+',' ',' | '.join(parts)).strip()
   if text:lines.append(text)
(root/'text-structured.txt').write_text('\n'.join(lines)+'\n')
print(len(lines))
