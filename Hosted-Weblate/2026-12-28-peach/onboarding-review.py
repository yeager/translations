import pathlib,json,re,collections
root=pathlib.Path(__file__).parent
src=json.loads((root/'original/onboarding/en.json').read_text())
def leaves(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from leaves(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
def replace(x,it):
 if isinstance(x,dict):return {k:replace(v,it) for k,v in x.items()}
 if isinstance(x,str):return next(it)
 return x
pairs={}
for line in (root/'onboarding-sv.tsv').read_text().splitlines():
 i,t=line.split('|',1);i=int(i)
 vals=t.split(' || ')
 for j,v in enumerate(vals):
  assert i+j not in pairs
  pairs[i+j]=v.replace('\\s',' ').replace('\\n','\n')
strings=list(leaves(src))
assert set(pairs)==set(range(len(strings))), (set(range(len(strings)))-set(pairs),set(pairs)-set(range(len(strings))))
for i,(k,s) in enumerate(strings):
 t=pairs[i]
 assert collections.Counter(re.findall(r'\{\{.*?\}\}',s))==collections.Counter(re.findall(r'\{\{.*?\}\}',t)),(i,k,s,t)
 assert s.count('\n')==t.count('\n'),(i,k)
 assert s.startswith(' ')==t.startswith(' '),(i,k,'start',repr(s),repr(t))
 assert s.endswith(' ')==t.endswith(' '),(i,k,'end',repr(s),repr(t))
(root/'reviewed').mkdir(exist_ok=True)
(root/'reviewed/onboarding.sv.json').write_text(json.dumps(replace(src,iter(pairs[i] for i in range(len(strings)))),ensure_ascii=False,indent=2)+'\n')
print(len(strings))
