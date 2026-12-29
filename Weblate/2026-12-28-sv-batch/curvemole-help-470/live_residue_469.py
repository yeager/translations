import polib,pathlib,re,json,collections
rx=re.compile(r'\b(?:the|your|with|without|cannot|failed|please|click|would|should|when|because|does|this|that|will|are|is|from|into|and|for|only|loading|prints|apart|settings|delete|unknown|missing|invalid)\b',re.I)
out=[]
for f in sorted(pathlib.Path('full-qa-397').glob('*.po')):
 for e in polib.pofile(str(f)):
  t=e.msgstr
  if not t:continue
  t=re.sub(r'%\([^)]+\)[a-zA-Z]|<[^>]+>|\{[^{}]*\}|\$\d+|%\w',' ',t)
  hits=rx.findall(t)
  if hits:out.append({'project':f.stem,'context':e.msgctxt,'source':e.msgid,'target':e.msgstr,'hits':hits})
json.dump(out,open('live-residue-469.json','w'),ensure_ascii=False,indent=2)
print(len(out),collections.Counter(x['project'] for x in out))
