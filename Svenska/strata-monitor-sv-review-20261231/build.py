from pathlib import Path
import json,re,polib
r=Path(__file__).resolve().parent
sources={n:json.loads((r/(n+'-en.json')).read_text()) for n in ('gui','gtui')}
out={};po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for f in ('monitor.tsv','perf.tsv'):
 for line in (r/f).read_text().splitlines():
  key,sv=line.split('\t',1);family,k=key.split(':',1);en=sources[family][k]
  marks=lambda s:sorted(re.findall(r'\{\d+\}',s))
  assert marks(en)==marks(sv),(key,en,sv)
  assert key not in out
  out[key]=sv;po.append(polib.POEntry(msgctxt=key,msgid=en,msgstr=sv))
(r/'reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(out.values())+'\n')
po.save(str(r/'catalog.po'))
print('Granskade poster',len(out))
