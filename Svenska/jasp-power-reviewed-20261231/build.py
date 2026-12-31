from pathlib import Path
import polib,json,xml.etree.ElementTree as ET
def table(path):
 out={}
 for line in Path(path).read_text().splitlines():
  k,v=line.split('|',1);out[int(k)]=v
 return out
meta={'Project-Id-Version':'jaspPower','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=n != 1;'}
r=polib.pofile('R-source.pot');r.metadata=meta
rt=table('reviewed-r.tsv')
plurals={}
for line in Path('plural-sv.tsv').read_text().splitlines():
 k,a,b=line.split('|',2);plurals[int(k)]=(a,b)
for i,e in enumerate(r):
 e.flags=[]
 if e.msgid_plural:
  a,b=plurals[i];e.msgstr_plural={0:a,1:b}
 else:e.msgstr=rt.get(i,'')
for source,target in json.loads(Path('supplement.json').read_text()).items():
 assert r.find(source) is None
 r.append(polib.POEntry(msgid=source,msgstr=target))
r.save('R-sv.po')
q=polib.POFile();q.metadata=dict(meta,**{'X-Qt-Contexts':'true'})
qt=table('reviewed-qml.tsv');unique={};i=0
for context in ET.parse('QML-source.ts').findall('.//context'):
 for m in context.findall('message'):
  source=m.findtext('source');comment=m.findtext('comment') or ''
  if source not in unique:unique[source]=len(unique)
  q.append(polib.POEntry(msgctxt=context.findtext('name')+'|'+comment,msgid=source,msgstr=qt.get(unique[source],'')))
  i+=1
q.save('QML-sv.po')
p=polib.POFile();p.metadata=meta
for n,cat in [('R',r),('QML',q)]:
 for e in cat:
  if e.msgstr or e.msgstr_plural:p.append(polib.POEntry(msgctxt=n+':'+(e.msgctxt or ''),msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr=e.msgstr,msgstr_plural=e.msgstr_plural))
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr or ' / '.join(e.msgstr_plural.values()) for e in p)+'\n')
print('Reviewed R',len(rt),'/',len(r),'QML unique',len(qt),'/',len(unique),'Qt occurrences',sum(bool(e.msgstr) for e in q),'/',len(q))
