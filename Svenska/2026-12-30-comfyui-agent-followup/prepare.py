import json,re,collections,csv
from pathlib import Path
p=Path(__file__).parent
base=p.parent
en=json.loads((base/'comfyui-sv-completion-20261230/source/en-main.json').read_text())
sv=json.loads((base/'comfyui-sv-workspace-followup-20261230/sv-main.json').read_text())
changes=[]
for key,translation in csv.reader((p/'translations.tsv').open(),delimiter='\t'):
 parts=key.split('.'); e=en;s=sv
 for part in parts[:-1]:e=e[part];s=s.setdefault(part,{})
 k=parts[-1];assert k not in s,key
 for pattern in [r'\{[\w.]+\}',r'\|']:
  assert collections.Counter(re.findall(pattern,e[k]))==collections.Counter(re.findall(pattern,translation)),key
 s[k]=translation;changes.append({'key':key,'en':e[k],'sv':translation})
prompts=[
 {'label':'Skapa en bild','prompt':'Skapa ett porträtt av en astronaut som svävar i rymden, med filmisk belysning'},
 {'label':'Skapa ett arbetsflöde för video','prompt':'Skapa ett arbetsflöde som gör video av en bild som jag själv kan lägga in'},
 {'label':'Börja med en idé','prompt':'Jag är ny på ComfyUI. Skapa ett enkelt arbetsflöde som gör bilder av text och förklara varje nod.'}
]
original=en['agent']['proactiveGreeting']['controlPrompts']
assert len(original)==len(prompts)
for i,(a,b) in enumerate(zip(original,prompts)):
 assert a.keys()==b.keys()
 for key in a:changes.append({'key':f'agent.proactiveGreeting.controlPrompts.{i}.{key}','en':a[key],'sv':b[key]})
sv['agent']['proactiveGreeting']['controlPrompts']=prompts
(p/'sv-main.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
