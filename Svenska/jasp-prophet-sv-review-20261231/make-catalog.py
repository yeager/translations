import polib
from pathlib import Path
p=polib.POFile();p.metadata=polib.pofile('R-sv.po').metadata
for n in ['R-sv','QML-sv']:
 for e in polib.pofile(n+'.po'):p.append(polib.POEntry(msgctxt=n+':'+(e.msgctxt or ''),msgid=e.msgid,msgstr=e.msgstr))
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
