from fluent.syntax import FluentParser,ast
from pathlib import Path
import json
p=Path(__file__).parent
rows=json.loads((p/'changes.json').read_text())
parser=FluentParser()
for r in rows:
 for field in ['source','after']:
  tree=parser.parse(r['key']+' '+r[field])
  assert len(tree.body)==1 and isinstance(tree.body[0],ast.Message),(r['key'],field)
print('Fluent syntax valid for',len(rows),'source/target pairs')
