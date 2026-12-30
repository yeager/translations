import json
from pathlib import Path
p=Path(__file__).parent
selected=json.loads((p/'selected.json').read_text())
changes=[]
def flat(x,path=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,path+(k,))
 else:yield path,x
def put(x,path,v):
 for k in path[:-1]:x=x[k]
 x[path[-1]]=v
for f in ['commands','main','settings']:
 en=json.load(open('/tmp/comfy-interface-current/en/'+f+'.json'))
 sv=json.load(open('/tmp/comfy-interface-current/sv/'+f+'.json'))
 old=dict(flat(sv))
 for path,source in flat(en):
  key=f+'.'+'.'.join(path)
  if key not in selected:continue
  after=selected[key]
  assert isinstance(source,str) and isinstance(old[path],str)
  if old[path]!=after:
   changes.append(dict(key=key,source=source,before=old[path],after=after))
   put(sv,path,after)
 if any(r['key'].startswith(f+'.') for r in changes):
  (p/(f+'.json')).write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
assert len(changes)==len(selected),(len(changes),len(selected))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Ändrade',len(changes))
