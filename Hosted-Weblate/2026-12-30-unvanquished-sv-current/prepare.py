import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
translations={
 'Individually':'Var för sig',
 'Armors':'Rustningar',
 'There is not enough room here to change armour.':'Det finns inte tillräckligt med utrymme för att byta rustning här.',
 'Not enough room here to change armour.':'För lite utrymme för att byta rustning här.',
 'There is no Overmind. An Overmind must be built before any other structure can be placed.':'Det finns ingen överintelligens. En överintelligens måste byggas innan andra strukturer kan placeras.',
 'There is no Overmind':'Det finns ingen överintelligens',
 'There can only be one Overmind. Deconstruct the existing one if you wish to move it.':'Det kan bara finnas en överintelligens. Demontera den befintliga om du vill flytta den.',
 'There can only be one Overmind':'Det kan bara finnas en överintelligens',
 'Your team cannot have any more leeches':'Ditt lag kan inte ha fler leech',
 'The Overmind cannot control any more structures. Deconstruct existing structures to build more.':'Överintelligensen kan inte styra fler strukturer. Demontera befintliga strukturer för att bygga fler.',
 'The Overmind cannot control any more structures':'Överintelligensen kan inte styra fler strukturer',
 'There is no Overmind. An Overmind must be built to allow you to upgrade.':'Det finns ingen överintelligens. En överintelligens måste byggas för att du ska kunna utvecklas.',
}
out=polib.POFile();out.metadata=live.metadata
for source,target in translations.items():
 matches=[e for e in live if e.msgid==source and not e.obsolete]
 assert len(matches)==1 and not matches[0].translated() and not matches[0].msgid_plural,source
 e=matches[0]
 out.append(polib.POEntry(msgid=source,msgstr=target,msgctxt=e.msgctxt,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
