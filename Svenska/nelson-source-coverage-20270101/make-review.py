from pathlib import Path
import json,polib
p=Path(__file__).parent
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
texts=[]
for f in sorted(p.glob('*en_US.json')):
 src=json.loads(f.read_text());sv=json.loads(p.joinpath(f.name.replace('en_US','sv_SE')).read_text())
 assert src.keys()==sv.keys()
 for k,v in src.items():
  po.append(polib.POEntry(msgctxt=f.name+':'+k,msgid=v or k,msgstr=sv[k]));texts.append(sv[k])
po.save(str(p/'focused.po'));(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Entries',len(po))
