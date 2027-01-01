import polib
from pathlib import Path
r=polib.pofile('R-sv.po');q=polib.pofile('QML-sv.po')
p=polib.POFile();p.metadata=r.metadata
for e in r:e.msgctxt='R';p.append(e)
for e in q:e.msgctxt='Qt|'+e.msgctxt;p.append(e)
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
