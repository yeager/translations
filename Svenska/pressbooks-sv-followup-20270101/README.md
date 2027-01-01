# Pressbooks – svensk komplettering

Källrevisionen finns i revision.txt. Av 1 634 poster var 308 översatta. Underlaget kompletterar 364 korta texter och 18 pluralposter. Totalt är 690 poster översatta och 944 återstår.

prepare.py bygger hela pressbooks-sv_SE.po från current.po och de granskade tabellerna. changes.json redovisar källtext och förslag. Befintliga översättningar lämnas orörda.

## Kontroller
- Msgfmt med formatkontroll passerade. verify.py testade 418 gettext- och pluraluppslag i den kompilerade katalogen.
- L10n-lint gav 0 fel och 6 varningar. Fem gäller svenska pluralformer som sammanfaller. En gäller ett felaktigt skiljetecken i engelskan.
- Svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen användes som stöd. Träffar på tekniska namn och formatmarkeringar kräver bedömning i sammanhang.

## Status
Detta är ett lokalt delunderlag. Pressbooks använder Crowdin för översättningar. Ingen Crowdin-uppladdning eller PR med katalogen har gjorts. De nya källnycklarna i PR 4646 ingår ännu inte i den kontrollerade dev-katalogen.
