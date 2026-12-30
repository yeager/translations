import json
from pathlib import Path
p=Path(__file__).parent
en=json.load(open('/tmp/comfy-node-en-current.json'))
sv=json.load(open('/tmp/comfy-node-sv-current.json'))
def parent(obj,key):
 parts=key.split('.')
 for part in parts[:-1]:obj=obj[part]
 return obj,parts[-1]
def get(obj,key):
 o,k=parent(obj,key);return o[k]
def put(obj,key,value):
 o,k=parent(obj,key);o[k]=value
texts=json.loads((p/'selected.json').read_text())
# Reuse only when the complete English message is identical.
by_source={}
for key,value in texts.items():
 source=get(en,key)
 if source in by_source:assert by_source[source]==value
 by_source[source]=value
def flatten(obj,prefix=()):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from flatten(v,prefix+(k,))
 else:yield prefix,obj
changes=[]
for parts,source in flatten(en):
 if not isinstance(source,str) or source not in by_source or parts[-1] not in ('description','tooltip','display_name'):continue
 key='.'.join(parts);before=get(sv,key);after=by_source[source]
 if before==after:continue
 put(sv,key,after)
 changes.append(dict(key=key,source=source,before=before,after=after))
assert len(changes)>=len(texts)
(p/'nodeDefs.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Ändrade',len(changes),'texter från',len(texts),'källtexter')
