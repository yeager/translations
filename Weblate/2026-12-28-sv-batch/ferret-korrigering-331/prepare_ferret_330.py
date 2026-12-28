import polib,re,collections
p=polib.pofile('ferret-330-current.po');out=polib.POFile();out.metadata=p.metadata
pat=lambda s:collections.Counter(re.findall(r'\{[\w]+\}|</?\d+>|\{[A-Z_]+\}',s))
for l in open('ferret-330.tsv'):
 i,t=l.rstrip('\n').split('|',1);e=p[int(i)]
 assert not e.translated() or 'fuzzy' in e.flags
 # ICU syntax is checked separately by comparing selector names and nesting.
 if ', plural,' in e.msgid:
  assert e.msgid.split(', plural,')[0]==t.split(', plural,')[0]
  assert re.findall(r'(?:=\d+|one|other)\s*\{',e.msgid)==re.findall(r'(?:=\d+|one|other)\s*\{',t)
 else:assert pat(e.msgid)==pat(t),(i,e.msgid,t)
 def shape(s):
  level=0
  for c in s:
   if c=='{':level+=1
   elif c=='}':level-=1
   assert level>=0
  assert level==0
 shape(t)
 for selector in re.findall(r'\b(?:one|other|zero|two|few|many|=\d+)\s*\{',e.msgid):
  assert selector in t,(i,selector)
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('ferret-330-qa.po');print(len(out))
