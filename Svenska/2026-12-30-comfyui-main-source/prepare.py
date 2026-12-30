import json,re,collections,csv
from pathlib import Path
p=Path(__file__).parent;base=p.parent
en=json.loads((base/'comfyui-sv-completion-20261230/source/en-main.json').read_text())
sv=json.loads((base/'comfyui-sv-interface-followup-20261230/sv-main.json').read_text())
changes=[]
for key,translation in csv.reader((p/'translations.tsv').open(),delimiter='\t'):
 if key.startswith('lateCustomNodes.step'):translation=translation.replace(chr(92)+'n',chr(10))
 parts=key.split('.');e=en;s=sv
 for part in parts[:-1]:e=e[part];s=s.setdefault(part,{})
 k=parts[-1];assert k not in s,key
 for pattern in [r'\{[\w.]+\}',r"\{'@'\}",r'@:[\w.]+',r'\|']:
  assert collections.Counter(re.findall(pattern,e[k]))==collections.Counter(re.findall(pattern,translation)),key
 s[k]=translation;changes.append({'key':key,'en':e[k],'sv':translation})
timeout=sv['errorCatalog']['runtimeErrors']['timeout']
source_timeout=en['errorCatalog']['runtimeErrors']['timeout']
for field in ['message','toastMessage']:
 translation='Arbetsflödet nådde abonnemangets högsta körtid (@:subscription.maxDuration.free på Free, @:subscription.maxDuration.pro på Pro och @:subscription.maxDuration.standard på övriga abonnemang). Minska bildupplösningen, batchstorleken eller arbetsflödets längd och kör igen.'
 changes.append({'key':'errorCatalog.runtimeErrors.timeout.'+field,'en':source_timeout[field],'sv':translation})
 timeout[field]=translation
(p/'sv-main.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
