# KeePassXC-Browser: svensk radgranskning

- Granskade båda Transifex-resurserna, 750 poster sammanlagt. De innehåller 363 olika källtexter; gemensamma texter granskades en gång och användes likadant i båda resurserna.
- Förbättrade 33 olika översättningstexter, synkade till båda resurserna där de förekommer (66 poster uppdaterade).
- Fresh API-avläsning efter uppladdning matchar exakt: 750/750; inga skillnader.
- Alla poster var omarkerade som granskade före granskningen. Transifex tillät inte att reviewer-status ändrades med den här rollen; översättningarna sparades ändå.

## Verktyg och terminologi

- Swedish TM innehöll 50 olika exakta källtextmatchningar (56 poster per resurs med upprepade källtexter); de jämfördes under granskningen.
- Termbanken: `Plugin → Insticksmodul`, `Extension/Add-on → Tillägg`, `URL → webbadress`, `Username → Användarnamn` och `Password → Lösenord`. KeePassXC-Browser benämner sig som webbläsartillägg; när källtexten uttryckligen säger plugin används `insticksmodul`.
- l10n-lint: 0 fel och 0 varningar per resurs.
- `msgfmt --check`: godkänd, 376 respektive 374 översatta meddelanden.
- svlang skrivregler: inga fel. svlang svengelska: inga flaggor.
- Hunspell flaggade 101 ordformer per resurs, främst produktnamn, API-termer och tekniska sammansättningar; inga uppenbara vanliga stavfel återstod vid manuell kontroll.
- Platshållare och HTML-taggar verifierades utan avvikelser.

## Resurser

- `messagesjson`: 376 granskade, 33 texter ändrade, 376 verifierade.
- `messagesjson_1`: 374 granskade, 33 texter ändrade, 374 verifierade.
