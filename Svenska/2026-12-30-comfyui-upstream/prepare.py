import json,csv,re,collections
from pathlib import Path
p=Path(__file__).parent
base=p.parent
snap=base/'comfyui-sv-final-main-20261230'
up=snap/'upstream'
def read(path):return json.loads(path.read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for x,y in d.items():yield from flat(y,k+(x,))
 else:yield k,d
def write(name,d):
 (p/f'sv-{name}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def put(d,k,v):
 for x in k[:-1]:d=d.setdefault(x,{})
 d[k[-1]]=v
def prune(s,e):
 if isinstance(e,dict) and isinstance(s,dict):
  return {k:prune(v,e[k]) for k,v in s.items() if k in e}
 return s
labels=read(p/'labels.json')
stats={};changes=[]
for name in ['main','settings','commands','nodeDefs']:
 en=read(up/f'en-{name}.json')
 if name=='main':sv=read(snap/'sv-main.json');old_en=read(base/'comfyui-sv-completion-20261230/source/en-main.json')
 else:
  sv=read(up/f'pr-sv-{name}.json') if name=='nodeDefs' else read(base/f'comfyui-sv-completion-20261230/sv-{name}.json')
  old_en=read(up/'pr-en-nodeDefs.json') if name=='nodeDefs' else read(base/f'comfyui-sv-completion-20261230/source/en-{name}.json')
 a=dict(flat(en));old=dict(flat(old_en));b=dict(flat(sv))
 assert all(a[k]==old[k] for k in a.keys()&old.keys()),name
 sv=prune(sv,en)
 rev=collections.defaultdict(set)
 for k,v in a.items():
  if k in b and old.get(k)==v and isinstance(v,str) and isinstance(b[k],str):
   rev[(k[-1],v)].add(b[k])
 if name=='main':
  for key,translation in csv.reader((p/'main.tsv').open(),delimiter='\t'):
   k=tuple(key.split('.'));assert k in a and k not in b
   put(sv,k,translation);changes.append({'file':name,'key':key,'en':a[k],'sv':translation,'method':'reviewed'})
 if name=='nodeDefs':
  for k in sorted(a.keys()-b.keys()):
   v=a[k];translation=None;method=None
   if v is None:method='null'
   elif isinstance(v,str) and len(rev[(k[-1],v)])==1:
    translation=next(iter(rev[(k[-1],v)]));method='exact same field and source'
   elif k[-1]=='name' and v in labels:
    translation=labels[v];method='reviewed label'
   if method:
    put(sv,k,translation)
    changes.append({'file':name,'key':'.'.join(k),'en':v,'sv':translation,'method':method})
 if name=='nodeDefs':
  literal_keys=[
   'ByteDanceSeedAudio.inputs.text_prompt.tooltip','ByteDanceSeedAudio.inputs.reference_mode.tooltip',
   'ByteDanceSeedreamLayerSeparationNode.outputs.4.tooltip','FishAudioTextToSpeech.inputs.text.tooltip',
   'SAM3_Detect.inputs.positive_coords.tooltip','SAM3_Detect.inputs.negative_coords.tooltip',
   'Vidu2ReferenceVideoNode.inputs.subjects.tooltip','ByteDanceSeedreamLayerSeparationNodeV2.outputs.4.tooltip']
  escapes={'@':"{'@'}",'{':"{'{'}",'}':"{'}'}"}
  for key in literal_keys:
   k=tuple(key.split('.'));original=dict(flat(sv))[k]
   escaped=''.join(escapes.get(c,c) for c in original)
   put(sv,k,escaped)
   changes.append({'file':name,'key':key,'en':a[k],'sv':escaped,'method':'escape literal Vue characters','before':original})
 new=dict(flat(sv))
 stats[name]={'source':len(a),'before_missing':len(a.keys()-b.keys()),'before_extra':len(b.keys()-a.keys()),'after_missing':len(a.keys()-new.keys()),'after_extra':len(new.keys()-a.keys())}
 write(name,sv)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'coverage.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
