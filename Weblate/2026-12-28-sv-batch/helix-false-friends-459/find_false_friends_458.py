import json,pathlib,re,collections
rules=[
(r'\b(?:sav\w*|save|saved|saving)\b',r'\b(?:rädd\w*|frälst\w*|fräls\w*)\b'),
(r'\b(?:bed|build plate)\b',r'\bsäng\w*\b'),
(r'\bconfidence\b',r'\bsjälvförtroende\w*\b'),
(r'\b(?:print|prints|printed|printing)\b',r'\bprints?\b'),
(r'\b(?:file|files)\b',r'\b(?:filen?al|fila|köa)\b'),
(r'\b(?:failed|failure)\b',r'\b(?:misslyckadats|misslyckatses)\b'),
(r'\b(?:delete|remove|deleted)\b',r'\b(?:raderadad|borttagadad)\b'),
(r'\b(?:high|higher|higher than)\b',r'\b(?:högre än än|högsta än)\b'),
(r'\b(?:settings|setting)\b',r'\binställningarnaa\b'),
(r'\b(?:missing|not found)\b',r'\b(?:saknadens|inte funnade)\b'),
(r'\b(?:folder|directory)\b',r'\b(?:vikare|katalogen över)\b'),
(r'\b(?:retry|try again)\b',r'\b(?:försök igen igen|återförsök igen)\b'),
]
out=[]
for f in sorted(pathlib.Path('aligned-candidates-457').glob('*.jsonl')):
 for line in f.open():
  x=json.loads(line);v=x['candidate']
  if not isinstance(v,str):continue
  s=' '.join(x['source'])
  for i,(a,b) in enumerate(rules):
   if re.search(a,s,re.I) and re.search(b,v,re.I):
    out.append({'project':f.stem,'context':x['context'],'source':s,'target':v,'rule':i})
json.dump(out,open('false-friends-458.json','w'),ensure_ascii=False,indent=2)
print(len(out),collections.Counter(x['rule'] for x in out),collections.Counter(x['project'] for x in out))
