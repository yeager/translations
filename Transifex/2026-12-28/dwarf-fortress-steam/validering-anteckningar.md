# Validering

- msgfmt --check: godkänd med saknade administrativa PO-huvudfält.
- l10n-lint utan --gtk: inga fel. Varningar avser bland annat upprepade böjningsfält i spelkoder.
- Egna jämförelser av narrativa platshållare: inga avvikelser.
- TBX-kontrollen ger kandidater för manuell bedömning. Böjning, homonymer och spelkoder ger även falska träffar.
- Hunspell kördes på svenska måltexter. Speltermer, sammansättningar, egennamn och kvarvarande tekniska kodfält ger stavningskandidater. Listan behöver fortsatt manuell bedömning.
- Två tidigare skrivningar nekades med HTTP 403. Se blocked.json.
- Felaktigt importerade mötestexter återställdes. rollback.json och restored-ids.json dokumenterar återställningen.

Tekniska REAGENT- och PRODUCT_TOKEN-värden återställdes och återlästes. ID:n finns i raw-restored.json.
