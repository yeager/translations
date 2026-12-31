from pathlib import Path
import collections,json,re,polib
p=Path(__file__).resolve().parent
en=json.loads((p/'en.json').read_text())
sv=json.loads((p/'sv.json').read_text())
assert en.keys()==sv.keys()
po=polib.POFile()
po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
texts=[]
marks=lambda s:collections.Counter(re.findall(r'\{[\w]+\}',s))
for key,source in en.items():
 target=sv[key]
 if isinstance(source,dict):
  assert isinstance(target,dict) and source.keys()==target.keys(),key
  pairs=[(key+' / '+f,s,target[f]) for f,s in source.items()]
 else:
  pairs=[(key,source,target)]
 for context,s,t in pairs:
  assert isinstance(t,str) and t.strip() and marks(s)==marks(t),(context,s,t)
  po.append(polib.POEntry(msgctxt=context,msgid=s,msgstr=t))
  texts.append(t)
po.save(str(p/'catalog.po'))
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print(len(en),'nycklar',len(texts),'textformer')
