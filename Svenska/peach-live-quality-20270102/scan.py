from pathlib import Path
import json,re,collections
p=Path(__file__).parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
rows=[]
for f in sorted(p.glob('*.en.json')):
 c=f.name.removesuffix('.en.json');a=dict(flat(json.loads(f.read_text())));b=dict(flat(json.loads((p/(c+'.sv.json')).read_text())))
 for k,en in a.items():
  sv=b.get(k,'')
  nums=lambda s:collections.Counter(re.findall(r'(?<![\w{])\d+(?:\.\d+)?(?![\w}])',re.sub(r'\{[^}]*\}|<[^>]*>|https?://\S+',' ',s)))
  if nums(en)!=nums(sv):rows.append(dict(component=c,key=k,en=en,sv=sv))
(p/'numeric-candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Numeric candidates',len(rows))
for i,r in enumerate(rows[:50]): print(i,r['component'],r['key'],repr(r['en'][:110]),'|',repr(r['sv'][:110]))
