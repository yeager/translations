from pathlib import Path
import json,re,polib
r=Path(__file__).resolve().parent
en=json.loads((r/'source-en.json').read_text())
out={}; po=polib.POFile(); po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for line in (r/'live.tsv').read_text().splitlines():
 n,sv=line.split('\t',1); key=n
 source=en[key]
 placeholders=lambda s:sorted(re.findall(r'\{\d+\}',s))
 assert placeholders(source)==placeholders(sv),(key,source,sv)
 assert key not in out
 out[key]=sv
 po.append(polib.POEntry(msgctxt='live:'+key,msgid=source,msgstr=sv))
(r/'live-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
po.save(str(r/'catalog.po'))
print('Granskade poster',len(out))
