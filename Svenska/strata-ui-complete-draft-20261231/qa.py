from pathlib import Path
import json,polib
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for f in ('gtui','gui','live'):
 en=load(f+'-en.json');sv=load(f+'-sv.json')
 for k,v in en.items():p.append(polib.POEntry(msgctxt=f+':'+k,msgid=v,msgstr=sv[k]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
