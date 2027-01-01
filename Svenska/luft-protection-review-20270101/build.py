import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
lines=(p/'translations.txt').read_text().splitlines()
assert len(rows)==len(lines)==31
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft protection review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r,line in zip(rows,lines):
 src,t=line.split('|',1)
 assert r['body']=='= '+src,(r['key'],r['body'],src)
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',t))
 for body in [src,t]:
  parsed=FluentParser().parse(r['key']+' = '+body).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),r['key']
 changes.append({'key':r['key'],'file':r['file'],'source':r['body'],'before':r['translation']['body'],'after':'= '+t})
 po.append(polib.POEntry(msgctxt=r['key'],msgid=src,msgstr=t));texts.append(t)
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Built',len(changes))
