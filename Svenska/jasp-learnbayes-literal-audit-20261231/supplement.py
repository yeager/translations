from pathlib import Path
import json,polib
root=Path(__file__).resolve().parent
p=polib.pofile(str(root/'R-sv.po'))
byid={e.msgid:e.msgstr for e in p}
manual={
 '%1$s past %2$s':'%1$s tidigare %2$s',
 'All':'Alla',
 'Bayes Factor':'Bayesfaktor',
 'Conditional':'Villkorlig',
 'Individual':'Enskild',
 'Joint':'Gemensam',
 'Marginal':'Marginell',
 'Normalized':'Normaliserad',
 'Stacked':'Staplad',
 'failure':'misslyckande',
 'failures':'misslyckanden',
 'observation':'observation',
 'observations':'observationer',
 'prior':'priorfördelning',
 'success':'framgång',
 'successes':'framgångar',
}
added=[]
for source in json.loads((root/'literal-keys.json').read_text()):
 if source in byid:continue
 if source in manual:target=manual[source]
 elif source.strip() in byid:
  left=source[:len(source)-len(source.lstrip())]
  right=source[len(source.rstrip()):]
  target=left+byid[source.strip()].strip()+right
 else:raise ValueError(repr(source))
 p.append(polib.POEntry(msgid=source,msgstr=target))
 added.append(source)
p.save(str(root/'R-sv-full.po'))
print('Supplemental exact keys:',len(added))
