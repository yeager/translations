from pathlib import Path
import polib,json,xml.etree.ElementTree as ET
def table(path):
 return {int(k):v for k,v in (line.split('|',1) for line in Path(path).read_text().splitlines())}
meta={'Project-Id-Version':'jaspEquivalenceTTests','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review draft','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=n != 1;'}
r=polib.pofile('R-source.pot');r.metadata=meta
rt=table('reviewed-r.tsv');assert set(rt)==set(range(len(r)))
layout=json.loads(Path('layout-sv.json').read_text())
for i,e in enumerate(r):e.msgstr=layout.get(str(i),rt[i]);e.flags=[]
for source,target in json.loads(Path('supplement.json').read_text()).items():
 assert r.find(source) is None
 r.append(polib.POEntry(msgid=source,msgstr=target))
r.save('R-sv.po')
q=polib.POFile();q.metadata=dict(meta,**{'X-Qt-Contexts':'true'})
qt=table('reviewed-qml.tsv');unique={}
for context in ET.parse('QML-source.ts').findall('.//context'):
 for m in context.findall('message'):
  source=m.findtext('source');comment=m.findtext('comment') or ''
  if source not in unique:unique[source]=len(unique)
  q.append(polib.POEntry(msgctxt=context.findtext('name')+'|'+comment,msgid=source,msgstr=qt[unique[source]]))
assert set(qt)==set(range(len(unique)))
q.save('QML-sv.po')
p=polib.POFile();p.metadata=meta
for n,cat in [('R',r),('QML',q)]:
 for e in cat:p.append(polib.POEntry(msgctxt=n+':'+(e.msgctxt or ''),msgid=e.msgid,msgstr=e.msgstr))
p.save('catalog.po');Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('R',len(r),'Qt',len(q),'unika Qt',len(unique))
