import polib
p=polib.pofile('rotorflight-format-checked-fuzzy.po')
changes={
153:'Start av enheten i starthanteraren: MISSLYCKADES',
154:'STM32 – tidsgränsen nåddes, programmering: MISSLYCKADES',
155:'Kommunikationen med STM32 misslyckades, felaktigt svar. Förväntat: $1 (0x$2), mottaget: $3 (0x$4)',
157:'Kommunikationen med starthanteraren misslyckades',
158:'Inget svar från starthanteraren, programmering: MISSLYCKADES',
168:'Programmering: MISSLYCKADES',
169:'Det gick inte att läsa in adressen för sektorn med alternativbyte. Orsaken är troligen lässkydd.',
170:'Det gick inte att läsa in adressen för sektorn med alternativbyte på grund av ett okänt fel. Avbryter.',
283:'GPS-räddningsläget är konfigurerat, men GPS har ännu inte låst på det antal satelliter som krävs.'
}
for e in p:
 if e.msgctxt and int(e.msgctxt) in changes:
  e.msgstr=changes.pop(int(e.msgctxt))
assert not changes
p.save('rotorflight-context-395.po')
