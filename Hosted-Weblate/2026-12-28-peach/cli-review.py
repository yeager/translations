import pathlib,json,re,collections
root=pathlib.Path(__file__).parent
src=json.loads((root/'original/cli/en.json').read_text())
def walk(x):
 if isinstance(x,dict):
  for v in x.values():yield from walk(v)
 elif isinstance(x,str):yield x
def replace(x,it):
 if isinstance(x,dict):return {k:replace(v,it) for k,v in x.items()}
 if isinstance(x,str):return next(it)
 return x
pairs={}
for line in (root/'cli-sv.tsv').read_text().splitlines():
 i,t=line.split('|',1);pairs[int(i)]=t.replace('\\n','\n').replace('\\s',' ')
strings=list(walk(src))
assert set(pairs)==set(range(len(strings)))
for i,s in enumerate(strings):
 assert collections.Counter(re.findall(r'\{\{.*?\}\}',s))==collections.Counter(re.findall(r'\{\{.*?\}\}',pairs[i])),(i,s,pairs[i])
 assert s.count('\n')==pairs[i].count('\n'),(i,repr(s),repr(pairs[i]))
(root/'reviewed').mkdir(exist_ok=True)
(root/'reviewed/cli.sv.json').write_text(json.dumps(replace(src,iter(pairs[i] for i in range(len(strings)))),ensure_ascii=False,indent=2)+'\n')
print(len(strings))
