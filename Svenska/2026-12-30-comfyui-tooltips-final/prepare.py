import json
from pathlib import Path
p=Path(__file__).parent
src=json.loads((p.parent/'comfyui-sv-final-main-20261230/upstream/en-nodeDefs.json').read_text())
sv=json.loads((p.parent/'comfyui-sv-inputs-followup-20261230/sv-nodeDefs.json').read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for x,y in d.items():yield from flat(y,k+(x,))
 else:yield k,d
def put(d,k,v):
 for x in k[:-1]:d=d.setdefault(x,{})
 d[k[-1]]=v
en=dict(flat(src));old=dict(flat(sv))
keys=json.loads((p/'sources.json').read_text())
lines=(p/'translations.txt').read_text().splitlines()
assert len(lines)<=len(keys) and all(lines)
def escape(t):
 return t.replace('{','§OPEN§').replace('}','§CLOSE§').replace('@',"{'@'}").replace('§OPEN§',"{'{'}").replace('§CLOSE§',"{'}'}")
m={k:escape(v) for k,v in zip(keys,lines)};changes=[]
for k,v in en.items():
 if k not in old and k[-1]=='tooltip' and v in m:
  put(sv,k,m[v]);changes.append({'path':k,'en':v,'sv':m[v]})
for name,data in [('sv-nodeDefs.json',sv),('changes.json',changes)]:
 (p/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
