import json,re,collections,csv
from pathlib import Path
p=Path(__file__).parent;base=p.parent
en=json.loads((base/'comfyui-sv-completion-20261230/source/en-main.json').read_text())
sv=json.loads((base/'comfyui-sv-deploy-followup-20261230/sv-main.json').read_text())
changes=[]
for key,translation in csv.reader((p/'translations.tsv').open(),delimiter='\t'):
 parts=key.split('.');e=en;s=sv
 for part in parts[:-1]:e=e[part];s=s.setdefault(part,{})
 k=parts[-1];assert k not in s,key
 for pattern in [r'\{[\w.]+\}',r'@:[\w.]+',r'\|']:
  assert collections.Counter(re.findall(pattern,e[k]))==collections.Counter(re.findall(pattern,translation)),key
 s[k]=translation;changes.append({'key':key,'en':e[k],'sv':translation})
(p/'sv-main.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
