from pathlib import Path
import xml.etree.ElementTree as ET
import polib,re,collections
rows={int(k):v.replace(r'\n','\n') for k,v in (l.split('|',1) for l in Path('reviewed-qml.tsv').read_text().splitlines())}
q=polib.POFile()
q.metadata=dict(polib.pofile('R-sv.po').metadata,**{'X-Qt-Contexts':'true'})
unique={}
for ctx in ET.parse('pr-extract/QML-source.ts').findall('.//context'):
 for m in ctx.findall('message'):
  s=m.findtext('source');comment=m.findtext('comment') or ''
  if s not in unique:unique[s]=len(unique)
  i=unique[s];t=rows[i]
  a=collections.Counter(re.findall(r'%\d+|%n',s));b=collections.Counter(re.findall(r'%\d+|%n',t))
  assert a==b,(i,a,b)
  q.append(polib.POEntry(msgctxt=ctx.findtext('name')+'|'+comment,msgid=s,msgstr=t))
assert set(rows)==set(range(len(unique)))
q.save('QML-sv.po')
Path('qt-text.txt').write_text('\n'.join(rows.values())+'\n')
print(len(q),len(unique))
