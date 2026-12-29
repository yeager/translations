"""Find Swedish values that are identical to the English Fluent value."""
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
import json,csv,sys
root=Path(__file__).resolve().parent
checkout=Path(sys.argv[1])
p=FluentParser();s=FluentSerializer()
def entries(path):
 return {('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in p.parse(path.read_text()).body if isinstance(n,(ast.Message,ast.Term))}
def patterns(n):
 return [('value',n.value)]+[(a.id.name,a.value) for a in n.attributes]
rows=[];total=0
for slug,path in json.loads((root/'supplements/manifest.json').read_text()).items():
 source_text=(checkout/path).read_text()
 en=entries(checkout/path);sv=entries(checkout/path.replace('/en/','/sv/'))
 for key,a in en.items():
  if key not in sv:continue
  total+=1
  bp=dict(patterns(sv[key]))
  for name,pat in patterns(a):
   b=bp.get(name)
   if pat is None or b is None:continue
   if pat.equals(b):
    text=source_text[pat.span.start:pat.span.end].strip()
    rows.append([path,key,name,text])
out=root/'qa/pr-identical-english.tsv'
with out.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_ALL,lineterminator='\n')
 w.writerow(['file','key','pattern','text']);w.writerows(rows)
print('messages',total,'identical patterns',len(rows))
for row in rows:
 if len(row[-1].split())>=4:print(row[1],row[-1][:160].replace('\n',' '))
