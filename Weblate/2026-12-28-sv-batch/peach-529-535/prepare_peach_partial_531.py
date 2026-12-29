import pathlib,json,re,collections
b=pathlib.Path(__file__).parent;o=b/'peach-partial-531';o.mkdir(exist_ok=True)
root=pathlib.Path('peach-sv-review')
count=re.compile(r'^(\{\{count(?:, number)?\}\}) ([a-zåäö]+)$')
rx=re.compile(r'\{\{[^{}]+\}\}')
def convert(src,sv,path,skipped):
 out={};done=set()
 for k,v in src.items():
  if k in done:continue
  if isinstance(v,dict):
   child=convert(v,sv[k],path+[k],skipped)
   if child:out[k]=child
  elif k.endswith('_one') and k[:-4]+'_other' in src:
   base=k[:-4];other=base+'_other';done.add(other)
   one=sv[k];many=sv[other]
   if one==many:out[base]=one
   else:
    m=count.fullmatch(many)
    if m and collections.Counter(rx.findall(one))==collections.Counter(rx.findall(many)):
     out[base]='Antal '+m[2]+': '+m[1]
    else:skipped.append('.'.join(path+[base]))
  elif k.endswith(('_other','_one','_zero','_two','_few','_many')):
   skipped.append('.'.join(path+[k]))
  else:out[k]=sv[k]
 return out
for c in ['follow','navigation','onboarding','settings','shell']:
 src=json.loads((root/'original'/c/'en.json').read_text());sv=json.loads((root/'reviewed'/(c+'.sv.json')).read_text());skip=[]
 out=convert(src,sv,[],skip)
 (o/(c+'.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 (o/(c+'-pending.json')).write_text(json.dumps(skip,ensure_ascii=False,indent=2)+'\n')
 print(c,'pending plural groups',len(skip))
