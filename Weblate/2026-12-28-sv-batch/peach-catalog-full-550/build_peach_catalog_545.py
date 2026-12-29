import pathlib,json,re,collections
b=pathlib.Path(__file__).parent;o=b/'peach-catalog-536';out=b/'peach-catalog-545';out.mkdir(exist_ok=True)
idx=json.loads((o/'index.json').read_text());tr={}
for line in (o/'sv.tsv').read_text().splitlines():
 i,v=line.split('|',1);tr[int(i)]=v.replace(chr(92)+"n", "\n")
src=json.loads(pathlib.Path('peach-sv-review/original/catalog/en.json').read_text())
by={r['source']:r['id'] for r in idx}
rx=re.compile(r'\{\{[^{}]+\}\}')
def put(d,p,v):
 for k in p[:-1]:d=d.setdefault(k,{})
 d[p[-1]]=v
pending=[];result={}
def walk(d,p=()):
 for k,v in d.items():
  if isinstance(v,dict):walk(v,p+(k,));continue
  if k.endswith('_one') and k[:-4]+'_other' in d:
   other=d[k[:-4]+'_other'];a=by[v];z=by[other]
   if a not in tr or z not in tr:continue
   one,many=tr[a],tr[z]
   if one==many:t=one
   else:
    m=re.fullmatch(r'(\{\{count(?:, number)?\}\}) ([a-zåäö]+)',many)
    if m and collections.Counter(rx.findall(one))==collections.Counter(rx.findall(many)):t='Antal '+m[2]+': '+m[1]
    else:pending.append({'key':'.'.join(p+(k[:-4],)),'one':one,'many':many,'source':v,'other':other});continue
   put(result,p+(k[:-4],),t)
  elif k.endswith(('_other','_one','_zero','_two','_few','_many')):continue
  elif by[v] in tr:
   t=tr[by[v]]
   if collections.Counter(rx.findall(v))!=collections.Counter(rx.findall(t)):
    pending.append({'key':'.'.join(p+(k,)),'source':v,'target':t,'error':'tokens'});continue
   put(result,p+(k,),t)
walk(src)
(out/'sv.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(out/'pending.json').write_text(json.dumps(pending,ensure_ascii=False,indent=2)+'\n')
print('translated IDs',len(tr),'pending',len(pending))
