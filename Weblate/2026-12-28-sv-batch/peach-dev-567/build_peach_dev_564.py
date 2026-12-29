import pathlib,json,re,collections,sys
b=pathlib.Path(__file__).parent;o=b/'peach-remaining-557';c=sys.argv[1]
src=json.loads(pathlib.Path(f'peach-sv-review/original/{c}/en.json').read_text())
idx=json.loads((o/(c+'-index.json')).read_text());by={r['source']:r['id'] for r in idx}
tr={}
for line in (o/(c+'-safe.tsv')).read_text().splitlines():
 i,v=line.split('|',1);tr[int(i)]=v.replace(chr(92)+'n','\n')
def align(src,t):
 return re.match(r"^\s*",src)[0]+t.strip()+re.search(r"\s*$",src)[0]
rx=re.compile(r'\{\{[^{}]+\}\}');out={};pending=[];skipped=[]
def put(d,p,v):
 for k in p[:-1]:d=d.setdefault(k,{})
 d[p[-1]]=v
def walk(d,p=()):
 for k,v in d.items():
  if isinstance(v,dict):walk(v,p+(k,));continue
  if k.endswith('_one') and k[:-4]+'_other' in d:
   z=d[k[:-4]+'_other'];a=by[v];zid=by[z]
   if a not in tr or zid not in tr:continue
   one,many=tr[a],tr[zid];key=p+(k[:-4],)
   if v!=v.strip() or z!=z.strip():skipped.append('.'.join(key));continue
   if one==many:t=one
   else:
    m=re.fullmatch(r'(\{\{count(?:, number)?\}\}) ([a-zåäö]+)',many)
    if m and set(rx.findall(one))==set(rx.findall(many)):t='Antal '+m[2]+': '+m[1]
    else:pending.append({'key':'.'.join(key),'source':v,'other':z,'one':one,'many':many});continue
  elif k.endswith(('_other','_one','_zero','_two','_few','_many')):continue
  elif by[v] in tr:
   key=p+(k,);t=tr[by[v]]
   if not re.search(r'[\w]',v):skipped.append('.'.join(key));continue
   t=align(v,t)
   if set(rx.findall(v))!=set(rx.findall(t)):pending.append({'key':'.'.join(key),'source':v,'target':t,'error':'tokens'});continue
  else:continue
  put(out,key,t)
walk(src)
dest=o/(c+'-built');dest.mkdir(exist_ok=True)
for f,data in [('base.json',out),('pending.json',pending),('skipped.json',skipped)]:
 (dest/f).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(c,len(tr),'pending',len(pending),'skipped',len(skipped))
