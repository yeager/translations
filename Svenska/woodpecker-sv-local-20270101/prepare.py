from pathlib import Path
import json,re,collections,polib
r=Path(__file__).parent
src=json.loads((r/'en.json').read_text())
leaves=json.loads((r/'leaves.json').read_text())
lines={}
for line in (r/'sv-lines.txt').read_text().splitlines():
 n,v=line.split('|',1);n=int(n);assert n not in lines;lines[n]=v.replace('\\n','\n')
assert set(lines)==set(range(len(leaves)))
out=json.loads((r/'en.json').read_text())
po=polib.POFile();po.metadata={'Project-Id-Version':'Woodpecker UI','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i,(path,source) in enumerate(leaves):
 value=lines[i];assert value
 assert collections.Counter(re.findall(r'\{(?:\w+)\}',source))==collections.Counter(re.findall(r'\{(?:\w+)\}',value)),(i,source,value)
 assert source.count('\n')==value.count('\n'),i
 dest=out
 for k in path[:-1]:dest=dest[k]
 dest[path[-1]]=value
 po.append(polib.POEntry(msgctxt='.'.join(path),msgid=source,msgstr=value))
(r/'sv.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
po.save(str(r/'review.po'))
(r/'text.txt').write_text('\n'.join(lines[i] for i in range(len(leaves)))+'\n')
print('Translated',len(po),'strings')
