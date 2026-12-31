import polib,xml.etree.ElementTree as ET
from pathlib import Path
def table(path):
 d={}
 for line in Path(path).read_text().splitlines():
  k,v=line.split('|',1);d[int(k)]=v
 return d
r=polib.pofile('R-source.pot');rt=table('R-sv.tsv')
assert set(rt)==set(range(len(r)))
r.metadata={'Project-Id-Version':'jaspProphet','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft','Language-Team':'Swedish','MIME-Version':'1.0','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=n != 1;'}
for i,e in enumerate(r):e.msgstr=rt[i]
r.save('R-sv.po')
q=polib.POFile();q.metadata=dict(r.metadata,**{'X-Qt-Contexts':'true'})
qt=table('QML-sv.tsv');i=0
for context in ET.parse('QML-source.ts').findall('.//context'):
 name=context.findtext('name')
 for m in context.findall('message'):
  source=m.findtext('source');comment=m.findtext('comment') or ''
  q.append(polib.POEntry(msgctxt=name+'|'+comment,msgid=source,msgstr=qt[i]));i+=1
assert i==len(qt)
q.save('QML-sv.po')
print('R',len(r),'Qt',len(q))
