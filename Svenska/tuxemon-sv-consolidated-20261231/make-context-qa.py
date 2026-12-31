import polib,collections
from pathlib import Path
src=polib.pofile(str(Path.home()/'.cache/tuxemon-runtime-sv-20261231/mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po'))
dst=polib.pofile('catalog.po')
english=collections.defaultdict(list)
for e in src: english[e.msgid].append(e.msgstr)
p=polib.POFile();p.metadata=dst.metadata.copy()
for e in dst:
 p.append(polib.POEntry(msgctxt=e.msgid,msgid=english[e.msgid][0],msgstr=e.msgstr))
p.save('context-qa/catalog.po')
print('Contextual entries',len(p))
