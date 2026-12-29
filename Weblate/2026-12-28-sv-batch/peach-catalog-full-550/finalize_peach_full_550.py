import pathlib,json,collections,re
b=pathlib.Path(__file__).parent;old=b/'peach-catalog-545';o=b/'peach-catalog-full-550';o.mkdir(exist_ok=True)
j=json.loads((old/'sv.json').read_text());pending=json.loads((old/'pending.json').read_text());neutral=json.loads((old/'neutral.json').read_text())
for line in (old/'neutral-more.tsv').read_text().splitlines():
 k,v=line.split('|',1);neutral[k]=v
skip=[]
rx=re.compile(r'\{\{[^{}]+\}\}')
for r in pending:
 k=r['key']
 if r['source']!=r['source'].strip():skip.append(k);continue
 t=neutral[k]
 a=set(rx.findall(r['source']));z=set(rx.findall(r['other']));v=set(rx.findall(t));assert a&z<=v<=a|z,(k,r['source'],t)
 d=j;parts=k.split('.')
 for p in parts[:-1]:d=d.setdefault(p,{})
 d[parts[-1]]=t
def clean(d,p=()):
 for k,v in list(d.items()):
  if isinstance(v,dict):clean(v,p+(k,))
  elif v!=v.strip() or not v.strip():del d[k];skip.append('.'.join(p+(k,)))
clean(j)
(o/'upload.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
(o/'skipped.json').write_text(json.dumps(skip,ensure_ascii=False,indent=2)+'\n')
print('Skipped',len(skip))
