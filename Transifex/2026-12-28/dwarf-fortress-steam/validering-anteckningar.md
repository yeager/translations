# Validering

- msgfmt --check: godkänd med saknade administrativa PO-huvudfält.
- l10n-lint utan --gtk: inga fel. Varningar avser bland annat upprepade böjningsfält i spelkoder.
- Egna jämförelser av narrativa platshållare: inga avvikelser.
- TBX-kontrollen ger kandidater för manuell bedömning. Böjning, homonymer och spelkoder ger även falska träffar.
- Hunspell kördes på svenska måltexter. Speltermer, sammansättningar, egennamn och kvarvarande tekniska kodfält ger stavningskandidater. Listan behöver fortsatt manuell bedömning.
- Två tidigare skrivningar nekades med HTTP 403. Se blocked.json.
- Felaktigt importerade mötestexter återställdes. rollback.json och restored-ids.json dokumenterar återställningen.

## Senaste kontrollpunkt

25 179 ändringar återlästa via API. 12 621 ursprungligen tomma rader saknar verifierad ändring enligt ögonblicksbilden. 53 skrivningar har någon gång nekats med HTTP 403, se denied.json. Några kan överlappa senare återlästa ändringar. l10n-lint rapporterar 0 fel och 619 varningar, bland annat upprepade böjningsfält och kodfragment. TBX och hunspell ger fortfarande kandidater som kräver manuell bedömning. Inget fullständigt godkännande av hela projektet har gjorts.
