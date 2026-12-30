import json
from pathlib import Path
p=Path(__file__).parent
src=json.loads((p.parent/'comfyui-sv-final-main-20261230/upstream/en-nodeDefs.json').read_text())
sv=json.loads((p.parent/'comfyui-sv-tooltips-followup-20261230/sv-nodeDefs.json').read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for x,y in d.items():yield from flat(y,k+(x,))
 else:yield k,d
def put(d,k,v):
 for x in k[:-1]:d=d.setdefault(x,{})
 d[k[-1]]=v
en=dict(flat(src));old=dict(flat(sv))
keys=json.loads((p/'all-sources.json').read_text())
lines=(p/'translations.txt').read_text().splitlines()
assert len(keys)==len(lines) and all(lines)
m=dict(zip(keys,lines));changes=[]
for k,v in en.items():
 if k not in old and k[-1]=='description' and v in m:
  put(sv,k,m[v]);changes.append({'path':k,'en':v,'sv':m[v]})
for name,data in [('sv-nodeDefs.json',sv),('changes.json',changes)]:
 (p/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
