from pathlib import Path
import json,re
p=Path(__file__).parent
def flat(x,prefix=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,prefix+'.'+k if prefix else k)
 elif isinstance(x,str):yield prefix,x
rows=[]
for f in sorted(p.glob('*.en.json')):
 c=f.name.removesuffix('.en.json')
 en=dict(flat(json.loads(f.read_text())))
 sv=dict(flat(json.loads((p/(c+'.sv.json')).read_text())))
 for k,a in en.items():
  b=sv.get(k)
  if b is None:continue
  if re.search(r'\b(?:never|cannot|can.t|must not|do not|don.t|not supported|not available|without|unable to)\b',a,re.I) and not re.search(r'\b(?:inte|aldrig|ej|utan|saknar|sakna|omöjlig\w*|kan ej|avstå\w*|förbjud\w*|ingen|inget|inga|icke|misslyck\w*|otillgänglig\w*|stöds ej|omöjligt)\b',b,re.I):
   rows.append(dict(component=c,key=k,en=a,sv=b))
(p/'candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Candidates',len(rows))
for i,r in enumerate(rows[:30]):print(i,r['component'],r['key'],repr(r['en'][:110]),'|',repr(r['sv'][:110]))
