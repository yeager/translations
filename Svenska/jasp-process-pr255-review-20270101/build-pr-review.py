import polib,xml.etree.ElementTree as ET
from pathlib import Path
qbase={m.findtext('source') for m in ET.parse('QML-source.ts').findall('.//message')}
t={'Benjamini-Yekutieli':'Benjamini-Yekutieli','Same value!':'Variabeln är redan vald!'}
meta={'Project-Id-Version':'jaspProcess PR 255','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
q=polib.POFile();q.metadata=dict(meta,**{'X-Qt-Contexts':'true'})
seen=set()
for c in ET.parse('pr-extract/QML-source.ts').findall('.//context'):
 for m in c.findall('message'):
  s=m.findtext('source')
  if s in qbase:continue
  q.append(polib.POEntry(msgctxt=c.findtext('name')+'|'+(m.findtext('comment') or ''),msgid=s,msgstr=t[s]))
  seen.add(s)
assert seen==set(t)
q.save('QML-added-sv.po')
p=polib.POFile();p.metadata=meta
for e in q:e.msgctxt='Qt|'+e.msgctxt;p.append(e)
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('Qt',len(q),'unique',len(seen))
