import json,re
from pathlib import Path
p=Path(__file__).parent
src=json.loads((p.parent/'comfyui-sv-final-main-20261230/upstream/en-nodeDefs.json').read_text())
sv=json.loads((p.parent/'comfyui-sv-descriptions-followup-20261230/sv-nodeDefs.json').read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for x,y in d.items():yield from flat(y,k+(x,))
 else:yield k,d
def put(d,k,v):
 for x in k[:-1]:d=d.setdefault(x,{})
 d[k[-1]]=v
en=dict(flat(src));old=dict(flat(sv))
labels=dict(line.split('\t',1) for line in (p/'labels.tsv').read_text().splitlines())
changes=[];unchanged=set()
for k,v in en.items():
 if k in old or k[-1]!='name' or not isinstance(v,str):continue
 if v in labels:t=labels[v]
 elif re.fullmatch(r'(?:[\w.]+\.|\w+_\d+|\w+_proj\.|\w+_out\.|\w+_video\.|\w+_modulation\.|3MF|STL|USDZ|freenoise|frame_1|joint)',v):
  t={'freenoise':'FreeNoise','joint':'Led'}.get(v,v)
 else:
  unchanged.add(v);continue
 put(sv,k,t);changes.append({'path':k,'en':v,'sv':t})
for name,data in [('sv-nodeDefs.json',sv),('changes.json',changes)]:
 (p/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Ändringar',len(changes),'Återstår',sorted(unchanged))
