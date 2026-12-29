import pathlib,json,re,collections
b=pathlib.Path(__file__).parent;o=b/'peach-partial-531';root=pathlib.Path('peach-sv-review')
rx=re.compile(r'\{\{[^{}]+\}\}')
def put(d,p,v):
 for k in p[:-1]:d=d.setdefault(k,{})
 d[p[-1]]=v
def walk(x,y,p=()):
 if isinstance(x,dict):
  for k,v in x.items():
   if k.endswith('_one') and k[:-4]+'_other' in x:
    z=k[:-4]+'_other'
    if y[k]!=y[z]:yield p+(k[:-4],),v,x[z],y[k],y[z]
   elif isinstance(v,dict):yield from walk(v,y[k],p+(k,))
for c in ['onboarding','settings','shell','follow']:
 src=json.loads((root/'original'/c/'en.json').read_text());sv=json.loads((root/'reviewed'/(c+'.sv.json')).read_text())
 skip=set(json.loads((o/(c+'-pending.json')).read_text()))
 rows=[r for r in walk(src,sv) if '.'.join(r[0]) in skip]
 d={}
 for line in (o/(c+'-neutral.tsv')).read_text().splitlines():
  i,v=line.split('|',1);d[int(i)]=v
 assert set(d)==set(range(len(rows))),(c,len(d),len(rows))
 out={}
 for i,(k,en1,en2,one,many) in enumerate(rows):
  a=set(rx.findall(en1))|set(rx.findall(en2));v=set(rx.findall(d[i]));common=set(rx.findall(en1))&set(rx.findall(en2))
  assert common<=v<=a,(c,i,common,v,a)
  put(out,k,d[i])
 (o/(c+'-neutral.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(c,len(rows))
