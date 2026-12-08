# Flare Engine: svensk radgranskning

Granskade båda svenska Transifex-resurserna, totalt 551 strängar. Inga strängar saknades. Förbättrade översättningar: 13 i data-pot och 187 i engine-pot, totalt 200. Alla ändringar skickades till Transifex och lästes tillbaka via API med exakt matchning: 20/20 respektive 531/531.

## Verktyg och terminologi

- Svensk TM hade 3 exakta matchningar i data-pot och 111 i engine-pot; matchningarna användes vid granskningen.
- Termbanken följdes för `Health → Hälsa`, `Loot → Byte`, `Mod → Modd`, `Joystick → Styrspak`, `Experience → Erfarenhet` och `Renderer → Renderare`.
- `msgfmt --check`: godkänd, 20 respektive 531 översatta meddelanden.
- l10n-lint: 0 fel och 0 varningar för båda resurserna.
- svlang svengelska: inga flaggor. Skrivreglerna hittar endast produktnamnet `ScrollLock` i engine-pot; det är ett tangentnamn och behölls.
- Hunspell flaggade 4 ordformer i data-pot och 120 i engine-pot, huvudsakligen namn, speltermer, tangentnamn och tekniska sammansättningar; inga uppenbara vanliga stavfel återstod vid manuell kontroll.
- Formatplatshållare verifierades utan avvikelser.
