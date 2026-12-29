import json,pathlib,re,collections
P=pathlib.Path
repeat=re.compile(r'\b([a-zåäö]{3,})\1\b|\b([a-zåäö]{3,})\s+\2\b',re.I)
english=re.compile(r'\b(?:the|your|with|without|cannot|failed|saved|please|click|would|should|when|because|does|this|that|will|are|is|not|from|into|and|for|only|error|loading|prints|prints|apart|range|settings|delete|unknown|missing|invalid)\b',re.I)
bad=re.compile(r'%\s+%|\(Millimeter/s\)|på engelska|\b(?:frälst|självförtroende|sängvärmen|lager splits|warping|upploadad|användaraccount)\b',re.I)
out=[]
for f in sorted(P('aligned-candidates-453').glob('*.jsonl')):
 for line in f.open():
  x=json.loads(line);v=x['candidate']
  if not isinstance(v,str):continue
  s=' '.join(x['source'])
  hits=[]
  if repeat.search(v):hits.append('repeat')
  if bad.search(v):hits.append('malformed')
  words=set(m.group().casefold() for m in english.finditer(v))-set(m.group().casefold() for m in english.finditer(s))
  if words:hits.append('english:'+','.join(sorted(words)))
  if hits:out.append({'project':f.stem,'context':x['context'],'source':s,'target':v,'flags':hits})
P('residue-456.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('candidates',len(out),collections.Counter(x['project'] for x in out))
print('repeat',sum('repeat' in x['flags'] for x in out),'malformed',sum('malformed' in x['flags'] for x in out))
