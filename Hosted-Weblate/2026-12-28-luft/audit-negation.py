"""Flag potential negation shifts for contextual Swedish review."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
import json,re,csv,sys
root=Path(__file__).resolve().parent
checkout=Path(sys.argv[1])
parser=FluentParser()
english=re.compile(r"\b(?:not|never|cannot|can't|couldn't|doesn't|don't|isn't|wasn't|without|no|won't|unable|unavailable|unreviewed|unencrypted)\b",re.I)
swedish=re.compile(r"\b(?:inte|ingen|inget|inga|ingenting|aldrig|utan|saknar|sakna|saknas|omöjlig|omöjligt|neka|nekas|ej|otillgänglig|otillgängligt|frånvaro|förhindrar|förhindras|hindrar|otillåten|omöjliga|ogiltig|otillräckligt|okrypterad|fel)\b",re.I)
def entries(p):
 return {n.id.name:n for n in parser.parse(p.read_text()).body if isinstance(n,ast.Message)}
def text(n):
 if isinstance(n,ast.TextElement):return n.value
 if isinstance(n,ast.BaseNode):return ' '.join(text(v) for k,v in vars(n).items() if k not in ('span','comment','id','key'))
 if isinstance(n,list):return ' '.join(map(text,n))
 return ''
rows=[]
for slug,path in json.loads((root/'supplements/manifest.json').read_text()).items():
 en=entries(checkout/path);sv=entries(checkout/path.replace('/en/','/sv/'))
 for key,a in en.items():
  if key not in sv:continue
  x,y=(re.sub(r"\s+"," ",text(n)).strip().replace('’',"'").replace('‘',"'") for n in (a,sv[key]))
  e,s=bool(english.search(x)),bool(swedish.search(y))
  if e!=s:rows.append([slug,key,'english-only' if e else 'swedish-only',x,y])
with (root/'qa/negation-candidates.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_ALL,lineterminator='\n')
 w.writerow(['area','key','direction','english','swedish']);w.writerows(rows)
from collections import Counter
print(dict(Counter(r[2] for r in rows)))
