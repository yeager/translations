import json,re,collections,csv,copy
from pathlib import Path
p=Path(__file__).parent;base=p.parent
en=json.loads((base/'comfyui-sv-completion-20261230/source/en-main.json').read_text())
sv=json.loads((base/'comfyui-sv-agent-followup-20261230/sv-main.json').read_text())
translations=dict(csv.reader((p/'translations.tsv').open(),delimiter='\t'))
changes=[]
def flat(d,k=()):
 if isinstance(d,dict):
  for a,b in d.items():yield from flat(b,k+(a,))
 else:yield k,d
def lookup(d,parts):
 for x in parts:d=d[x]
 return d
for key,translation in translations.items():
 parts=key.split('.'); e=en;s=sv
 for part in parts[:-1]:e=e[part];s=s.setdefault(part,{})
 k=parts[-1];assert k not in s,key
 s[k]=translation
# Reuse identical source messages and Vue linked messages for all missing error fields.
target=dict(flat(sv))
for parts,value in flat(en):
 if parts[0]!='errorCatalog' or parts in target:continue
 if value.startswith('@:'):
  linked=value[2:].split('.')
  assert isinstance(lookup(sv,linked),str),(parts,linked)
  translation=value
 else:
  matches=[(k,v) for k,v in flat(en) if v==value and '.'.join(k) in translations]
  assert matches,('untranslated',parts,value)
  translation=translations['.'.join(matches[0][0])]
 d=sv
 for k in parts[:-1]:d=d.setdefault(k,{})
 d[parts[-1]]=translation
new=dict(flat(sv));old=dict(flat(json.loads((base/'comfyui-sv-agent-followup-20261230/sv-main.json').read_text())))
for parts,v in new.items():
 if parts in old:continue
 source=lookup(en,parts)
 for pattern in [r'\{[\w.]+\}',r'@:[\w.]+',r'\|']:
  assert collections.Counter(re.findall(pattern,source))==collections.Counter(re.findall(pattern,v)),parts
 changes.append({'key':'.'.join(parts),'en':source,'sv':v})
(p/'sv-main.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
