import polib
p=polib.pofile('gameslib-validation-q.po')
fix={"Invalid field promotion. You can only promote to piece sizes you don't already control.":"Ogiltig befordran på fältet. Du kan bara befordra till pjässtortlekar du inte redan kontrollerar.","You can't just undo you opponent's move.":"Du kan inte bara upphäva motståndarens drag."}
o=polib.POFile();o.metadata=p.metadata
for e in p:
 if e.msgid in fix:
  e.msgstr=fix[e.msgid].replace('pjässtortlekar','pjässtorl ekar'.replace(' ',''));o.append(e)
assert len(o)==2
o.save('gameslib-q-correction.po')
