"""Find potential meaning shifts for manual inspection, without changing translations."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
import json,re
root=Path(__file__).resolve().parent
p=FluentParser()
def entries(path):
 return {('-' if isinstance(x,ast.Term) else '')+x.id.name:x for x in p.parse(path.read_text()).body if isinstance(x,(ast.Message,ast.Term))}
def plain(x):
 if isinstance(x,ast.TextElement):return x.value
 if isinstance(x,ast.BaseNode):return ' '.join(plain(v) for k,v in vars(x).items() if k!='span')
 if isinstance(x,list):return ' '.join(plain(v) for v in x)
 return ''
neg_en=re.compile(r"\b(?:not|no|never|cannot|can.t|couldn.t|isn.t|aren.t|won.t|don.t|doesn.t|without|nothing|nobody)\b",re.I)
neg_sv=re.compile(r'\b(?:inte|ingen|inget|inga|aldrig|utan|ingenting|varken|saknas|sakna|saknar|omöjlig\w*|avbrut\w*|nekad\w*)\b',re.I)
out=[]
for slug in json.loads((root/'supplements/manifest.json').read_text()):
 a=entries(root/'original/supplements'/slug/'locales/en/messages.ftl')
 b=entries(root/'reviewed/supplements'/slug/'locales/sv/messages.ftl')
 for k in a:
  en=' '.join(plain(a[k]).split());sv=' '.join(plain(b[k]).split())
  if neg_en.search(en) and not neg_sv.search(sv):out.append([slug,k,' '.join(en.split()),' '.join(sv.split())])
path=root/'qa/semantic-risk.tsv'
path.write_text('area\tkey\tEnglish\tSwedish\n'+''.join('\t'.join(x)+'\n' for x in out))
print(len(out),'potential negation shifts')
