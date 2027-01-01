import json,re
from collections import Counter
from pathlib import Path
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items(): yield from flat(v,p+(k,))
 elif isinstance(x,list):
  for i,v in enumerate(x): yield from flat(v,p+(i,))
 else: yield p,x
a=dict(flat(json.load(open('en.json')))); b=dict(flat(json.load(open('sv-reviewed.json'))))
assert a.keys()==b.keys()
pat=r'{{[^{}]+}}|\$\{[^{}]+\}|%\w|<[^>]+>'
bad=[(k,v,b[k]) for k,v in a.items() if isinstance(v,str) and Counter(re.findall(pat,v))!=Counter(re.findall(pat,b[k]))]
print('Leaves',len(a),'format differences',len(bad))
for x in bad[:12]: print(x)
assert not bad
q=lambda s:json.dumps(s,ensure_ascii=False)
with open('catalog.po','w') as po,open('text.txt','w') as txt:
 po.write('msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n')
 for k,v in a.items():
  if not isinstance(v,str) or not v: continue
  t=b[k]
  po.write('msgctxt '+q('.'.join(map(str,k)))+'\nmsgid '+q(v)+'\nmsgstr '+q(t)+'\n\n')
  txt.write(t.replace('\n',' ')+'\n')
print('Long unchanged',sum(isinstance(v,str) and len(v)>35 and v==b[k] for k,v in a.items()))
