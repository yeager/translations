import json,pathlib,re
p=pathlib.Path(__file__).parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
out=[]
for f in sorted(p.glob('*.en.json')):
 a=dict(flat(json.loads(f.read_text())));b=dict(flat(json.loads(f.with_name(f.name.replace('.en.','.sv.')).read_text())))
 for k,v in a.items():
  t=b.get(k,b.get(re.sub('_(one|other|zero|two|few|many)$','',k)))
  if t is None:continue
  if re.search(r'\b(not|never|cannot|can.t|without|failed|unable|disabled|unless)\b',v,re.I) and not re.search(r'\b(inte|ej|utan|aldrig|omöjlig\w*|misslyck\w*|avaktiver\w*|inaktiver\w*|sakna\w*|ing(en|et|a)|kan ej|fel\w*|förhindra\w*|stäng\w*|avstäng\w*|om inte|om du inte)\b',t,re.I):
   out.append(dict(component=f.name.split('.')[0],key=k,source=v,target=t))
(p/'negation-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(len(out))
for r in out:print(r['component'],r['key'],repr(r['source'][:130]),'=>',repr(r['target'][:130]))
