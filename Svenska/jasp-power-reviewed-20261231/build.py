from pathlib import Path
import polib,xml.etree.ElementTree as ET
def table(path):
 out={}
 for line in Path(path).read_text().splitlines():
  k,v=line.split('|',1);out[int(k)]=v
 return out
meta={'Project-Id-Version':'jaspPower','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=n != 1;'}
r=polib.pofile('R-source.pot');r.metadata=meta
rt=table('reviewed-r.tsv')
for i,e in enumerate(r):e.msgstr=rt.get(i,'');e.flags=[]
r.save('R-sv-partial.po')
q=polib.POFile();q.metadata=dict(meta,**{'X-Qt-Contexts':'true'})
qt=table('reviewed-qml.tsv');unique={};i=0
for context in ET.parse('QML-source.ts').findall('.//context'):
 for m in context.findall('message'):
  source=m.findtext('source');comment=m.findtext('comment') or ''
  if source not in unique:unique[source]=len(unique)
  q.append(polib.POEntry(msgctxt=context.findtext('name')+'|'+comment,msgid=source,msgstr=qt.get(unique[source],'')))
  i+=1
q.save('QML-sv-partial.po')
p=polib.POFile();p.metadata=meta
for n,cat in [('R',r),('QML',q)]:
 for e in cat:
  if e.msgstr:p.append(polib.POEntry(msgctxt=n+':'+(e.msgctxt or ''),msgid=e.msgid,msgstr=e.msgstr))
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('Reviewed R',len(rt),'/',len(r),'QML unique',len(qt),'/',len(unique),'Qt occurrences',sum(bool(e.msgstr) for e in q),'/',len(q))
