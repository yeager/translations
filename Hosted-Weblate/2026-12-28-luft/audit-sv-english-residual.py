"""Flag likely English words in Swedish Fluent text, including attributes."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
import json,re,csv,sys
root=Path(__file__).resolve().parent
checkout=Path(sys.argv[1])
pattern=re.compile(r"\b(?:the|your|you|this|these|those|could|cannot|couldn.t|would|without|with|when|where|which|failed|please|not|doesn.t|isn.t|will|must|should|from|into|and|for|to|of|are|has|was|were|can|all|only|on|off|open|close|save|cancel|copy|delete|remove|update|settings|files|folder|error|warning)\b",re.I)
def walk(x):
 if isinstance(x,ast.TextElement):yield x.value
 elif isinstance(x,ast.BaseNode):
  for k,v in vars(x).items():
   if k not in ('span','comment'):yield from walk(v)
 elif isinstance(x,list):
  for v in x:yield from walk(v)
rows=[]
for slug,path in json.loads((root/'supplements/manifest.json').read_text()).items():
 for node in FluentParser().parse((checkout/path.replace('/en/','/sv/')).read_text()).body:
  if not isinstance(node,(ast.Message,ast.Term)):continue
  text=' '.join(walk(node));matches=pattern.findall(text)
  if matches:rows.append([slug,node.id.name,', '.join(matches),text])
with (root/'qa/pr-suspected-english.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_ALL,lineterminator='\n')
 w.writerow(['area','key','matches','text']);w.writerows(rows)
print('Candidate messages',len(rows),'(includes commands, markup and firmware labels)')
