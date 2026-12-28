import polib
p=polib.pofile('gameslib-validation-y.po')
o=polib.POFile();o.metadata=p.metadata
for e in p:
 if 'retirerarar' in e.msgstr:
  e.msgstr=e.msgstr.replace('retirerarar','retirerar');o.append(e)
assert len(o)==2
o.save('gameslib-y-correction.po')
