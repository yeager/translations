import polib
p=polib.pofile('live-sources/abstract-play/gameslib/source.po')
e=next(e for e in p if e.msgctxt=='status.DAMAGE')
o=polib.POFile();o.metadata=polib.pofile('gameslib-structured.po').metadata
o.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr='Mottagen skada'));o.save('gameslib-correction.po')
