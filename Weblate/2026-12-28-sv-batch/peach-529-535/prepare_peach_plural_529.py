import pathlib,json,re,collections
b=pathlib.Path(__file__).parent;o=b/'peach-plural-529'
a=json.loads(pathlib.Path('peach-sv-review/original/cleanup/en.json').read_text())
sv=json.loads(pathlib.Path('peach-sv-review/reviewed/cleanup.sv.json').read_text())
def walk(x,y,p=()):
 if isinstance(x,dict):
  for k,v in x.items():
   if k.endswith('_one') and k[:-4]+'_other' in x:
    z=k[:-4]+'_other'
    if y[k]!=y[z]:yield p+(k[:-4],),y[k],y[z]
   elif isinstance(v,dict):yield from walk(v,y[k],p+(k,))
rows=list(walk(a,sv));d={}
for l in (o/'cleanup-neutral.tsv').read_text().splitlines():
 i,v=l.split('|',1);d[int(i)]=v
assert set(d)==set(range(len(rows))),(len(d),len(rows))
rx=re.compile(r'\{\{[^{}]+\}\}')
def put(d,p,v):
 for k in p[:-1]:d=d.setdefault(k,{})
 d[p[-1]]=v
out={};baseline={}
for i,(k,one,other) in enumerate(rows):
 assert collections.Counter(rx.findall(one))==collections.Counter(rx.findall(d[i])),(i,one,d[i])
 put(out,k,d[i]);put(baseline,k,one)
(o/'cleanup-neutral.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(o/'baseline.json').write_text(json.dumps(baseline,ensure_ascii=False,indent=2)+'\n')
print('neutral groups',len(rows))
