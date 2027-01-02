import polib,json
from pathlib import Path
p=polib.pofile('original.po')
e=p[1211];old=e.msgstr
e.msgstr='Om åtkomstkoden anger att endast vissa uppgifter i dokumentet får undantas från insyn kan en ”offentlig variant” skapas utan dessa uppgifter. Den offentliga varianten kan därför undantas från avskärmning.'
p.save('candidate.po')
f=polib.POFile();f.append(e);f.save('focused.po')
Path('changes.json').write_text(json.dumps([{'source':e.msgid,'old':old,'new':e.msgstr}],ensure_ascii=False,indent=2))
Path('focused.txt').write_text(e.msgstr)
