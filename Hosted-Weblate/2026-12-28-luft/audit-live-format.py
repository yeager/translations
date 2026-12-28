"""Flag structural differences in live Babblebird values for human review."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
from collections import Counter
import json,csv
root=Path(__file__).resolve().parent
parser=FluentParser()
def parse(key,body):
 nodes=parser.parse(key+' '+body).body
 return next((x for x in nodes if isinstance(x,(ast.Message,ast.Term))),None) if not any(isinstance(x,ast.Junk) for x in nodes) else None
def signature(node):
 c=Counter()
 def walk(x):
  if isinstance(x,ast.VariableReference):c['variable:'+x.id.name]+=1
  if isinstance(x,ast.TermReference):c['term:'+x.id.name]+=1
  if isinstance(x,ast.Attribute):c['attribute:'+x.id.name]+=1
  if isinstance(x,ast.BaseNode):
   for k,v in vars(x).items():
    if k not in ('span','comment'):walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(node)
 return c
snap=json.loads(Path('/tmp/luft-babblebird-live.json').read_text())
issues=[];total=0
for area,rows in snap.items():
 for row in rows:
  tr=row['translation']
  if not tr:continue
  total+=1
  en=parse(row['key'],row['body']);sv=parse(row['key'],tr['body'])
  if en is None or sv is None:
   issues.append([area,row['file'],row['key'],'parse failure']);continue
  a,b=signature(en),signature(sv)
  if a!=b:issues.append([area,row['file'],row['key'],json.dumps({'source_only':dict(a-b),'target_only':dict(b-a)},ensure_ascii=False)])
out=root/'qa/babblebird/live-format-review.tsv'
with out.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['area','file','key','reason']);w.writerows(issues)
print(f'{total} translated rows checked, {len(issues)} need structural review')
