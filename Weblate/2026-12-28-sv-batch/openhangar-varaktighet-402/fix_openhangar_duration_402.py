import polib
for f in ['openhangar-upstream-current-draft.po','openhangar-web-actual-context-draft.po']:
 p=polib.pofile(f)
 e=next(e for e in p if e.msgid=='Minimum duration cannot exceed maximum duration.')
 assert e.msgstr in ['Minsta varaktighet får inte överskridas av maximal varaktighet.','Minimitiden får inte vara längre än maximitiden.']
 e.msgstr='Minimitiden får inte vara längre än maximitiden.'
 p.save(f)
