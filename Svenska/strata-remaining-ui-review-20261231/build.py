from pathlib import Path
import json,re,polib
r=Path(__file__).resolve().parent
load=lambda p:json.loads(p.read_text())
sources={f:load(r/(f+'-missing.json')) for f in ('gtui','gui','live')}
out={f:{} for f in sources};po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
def add(f,k,sv):
 en=sources[f][k]
 marks=lambda s:sorted(re.findall(r'\{\d+\}',s))
 assert marks(en)==marks(sv),(f,k,en,sv)
 assert k not in out[f]
 out[f][k]=sv;po.append(polib.POEntry(msgctxt=f+':'+k,msgid=en,msgstr=sv))
for f in ('gtui','live'):
 for line in (r/(f+'.tsv')).read_text().splitlines():
  k,sv=line.split('\t',1);add(f,k,sv)
for prefix,file,n in [('pref','gui-pref.txt',26),('sst','gui-sst.txt',63)]:
 lines=(r/file).read_text().splitlines();assert len(lines)==n
 for i,sv in enumerate(lines,1):add('gui',prefix+f'{i:02d}',sv)
for f in sources:
 assert out[f].keys()==sources[f].keys(),(f,sources[f].keys()-out[f].keys())
 (r/(f+'-reviewed.json')).write_text(json.dumps(out[f],ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
po.save(str(r/'catalog.po'))
print('Granskade poster',len(po))
