from pathlib import Path
import collections,json,re,polib
root=Path(__file__).resolve().parent
p=root/'catalogs'
po=polib.POFile()
po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
texts=[]
marks=lambda s:collections.Counter(re.findall(r'\{[\w]+\}',s))
for svfile in sorted(p.glob('*-sv.json'))+[p/'sv.json']:
 enfile=p/(svfile.name.replace('-sv.json','-en.json') if svfile.name!='sv.json' else 'en.json')
 en=json.loads(enfile.read_text());sv=json.loads(svfile.read_text())
 assert en.keys()==sv.keys(),svfile
 for k,source in en.items():
  target=sv[k]
  pairs=[(k+' / '+f,s,target[f]) for f,s in source.items()] if isinstance(source,dict) else [(k,source,target)]
  for context,s,t in pairs:
   expected=marks(s)
   if svfile.name=='sv.json' and k=='s2463': expected.pop('{1}',None)
   assert isinstance(t,str) and t.strip() and marks(t)==expected,(svfile.name,context,s,t)
   po.append(polib.POEntry(msgctxt=svfile.name+':'+context,msgid=s,msgstr=t));texts.append(t)
po.save(str(root/'catalog.po'))
(root/'text.txt').write_text('\n'.join(texts)+'\n')
print(len(po),'textformer')
