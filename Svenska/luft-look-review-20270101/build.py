import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text());vals=(p/'translations.txt').read_text().splitlines()
assert len(rows)==len(vals)==5
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft look and feel review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[]
for r,t in zip(rows,vals):
 src=r['body']; assert src.startswith('= ')
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',t)),r['key']
 for body in [src,'= '+t]:
  parsed=FluentParser().parse(r['key']+' '+body).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),r['key']
 changes.append({'key':r['key'],'file':r['file'],'source':src,'before':r['translation']['body'],'after':'= '+t})
 po.append(polib.POEntry(msgctxt=r['key'],msgid=src[2:],msgstr=t))
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(vals)+'\n')
print('Built',len(changes))
