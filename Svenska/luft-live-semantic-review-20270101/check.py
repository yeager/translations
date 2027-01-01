from pathlib import Path
import json,re,csv,collections
from fluent.syntax import FluentParser,ast
root=Path(__file__).resolve().parent
snap=json.loads(Path('/tmp/luft-babblebird-live.json').read_text())
parser=FluentParser()
en=re.compile(r"\b(?:not|never|cannot|can't|couldn't|doesn't|don't|isn't|wasn't|without|no|won't|unable|unavailable|unreviewed|unencrypted)\b",re.I)
sv=re.compile(r"\b(?:inte|ingen|inget|inga|ingenting|aldrig|utan|saknar|sakna|saknas|omöjlig|omöjligt|neka|nekas|ej|otillgänglig|otillgängligt|frånvaro|förhindrar|förhindras|hindrar|otillåten|omöjliga|ogiltig|otillräckligt|okrypterad|fel)\b",re.I)
def text(n):
 if isinstance(n,ast.TextElement):return n.value
 if isinstance(n,ast.BaseNode):return ' '.join(text(v) for k,v in vars(n).items() if k not in ('span','comment','id','key'))
 if isinstance(n,list):return ' '.join(map(text,n))
 return ''
def plain(key,body):
 nodes=parser.parse(key+' '+body).body
 return re.sub(r'\s+',' ',text(nodes)).strip().replace('’',"'").replace('‘',"'")
rows=[];counts=collections.Counter()
for area,items in snap.items():
 for r in items:
  if not r['translation']:continue
  a=plain(r['key'],r['body']);b=plain(r['key'],r['translation']['body'])
  x,y=bool(en.search(a)),bool(sv.search(b))
  if x!=y:
   d='english-only' if x else 'swedish-only';counts[d]+=1
   rows.append([area,r['file'],r['key'],d,a,b])
with (root/'candidates.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['area','file','key','direction','english','swedish']);w.writerows(rows)
print(dict(counts))
