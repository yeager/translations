# MuseScore Studio: granskning av svensk l10n

Katalogerna gäller MuseScore Studio 4.7.8 (källsnapshot 2026-12-03). Granskningen gäller endast `sv`; `sv_SE` har inte ändrats. Svenska måltexter granskades mot engelska källsträngar, Qt-kontexter och instrumentkommentarer. Tidigare svenska översättningar användes inte som facit.

## Terminologi och fel som rättats

`musescore-terminology.csv` dokumenterar termer och kontext. Exempel:

- `score`: **partitur** för dokumentet i redigeraren och filåtgärder; **noter** för offentliga verk på MuseScore.com.
- `staff` / `staves`: **notrad** / **notrader**; `voice` i notskrift: **stämma**.
- `measure repeat`: **taktrepris**; `tie`: **bindebåge**; `slur`: **legatobåge**.
- `hammered dulcimer`: **hackbräde**; mountain/Appalachian dulcimer: **appalachiskt hackbräde**.
- steel pan: **stålpanna**, plural **stålpannor**; instrumentnamn och varianter har granskats i sammanhang.

Granskningen rättade bland annat felöversatta stålpannor, engelska eller felaktiga instrumentnamn, tuplettexter, stavfel, citattecken och kortkommandon. Den korrigerade också panflöjtsbeskrivningen, instrumentbeskrivningar, en importinstruktion, en ljudav/på-inställning och Unicode-områdesnamn. Engelska etiketter för Braille ersattes med punktskrift och stavningen av gagaku rättades. Flera grammatikfel rättades, och terminologin skiljer nu mellan sidbrytningar och systembrytningar. Den generiska palettetiketten översattes också.

Kontextgranskningen rättade också falsk-vän-översättningen av *engraving* som ”tryck” och flera fel där *score* hade blivit ”stycke” eller ”notblad”; termerna rättades till **notbild**, **partitur** eller **noter** efter sammanhang. En felaktig justeringsöversättning samt palett-, klammer-, systemtext- och notnamnstermer rättades också. Layoutinställningarna skiljer nu korrekt mellan notsystem och notrader. Bindebåge och legatobåge används konsekvent för tie och slur, även i partiella bågar och åtgärdsnamn. Ett notskaftsstreck hade felaktigt blivit en tvärbalk och rättades till snedstreck på notskaft. Tonartsförtecken, systemhuvud, avstånd mellan notrader och minsta avstånd mellan sångtextens stavelser har också korrigerats i stilinställningarna. Stavfel i högkontrast- och tenutoetiketter samt MIDI- och säkerhetskopieringstexter har rättats. Export- och inställningsgenomgången rättade även statusen för ljudbearbetning, molnsynkronisering, ljudbitdjup och notposition vid MNX-export. MIDI-velocity heter nu anslagsstyrka även i note properties och inspektorn. Filflödet skiljer tydligare mellan lokal sparning, molnsynkronisering och återställning till senast sparade version. Notinmatning och redigering använder nu konsekventa etiketter för notvärden och transponerad tonhöjd. Repetitionsbokstäver benämns enligt den svenska handboken, och layout-/tillgänglighetsetiketter har språkgranskats. Dragspelssymbolernas etiketter har också fått svensk terminologi. Gitarrens tremolo bar-notationsobjekt benämns enligt handboken som tremolo-linje, och ytterligare egenskaps- och balketiketter har förtydligats. Gitarrglidningar benämns enligt handbokens Glid in/Glid ut, och egenskapsnamn för ornament och gitarrdykningar har korrigerats. Stavfel och en kvarlämnad engelsk menyrad har också rättats. Tydliga interpunktionsfel i etiketter och beskrivningar har också rättats. Notinmatningens snabbkommandon har språkgranskats för tydligare riktning och markering. Bracket-objekt kallas klamrar, brace skiljs ut som svängd klammer när formen är relevant, medan balk används för beam; även den versala etiketten för skaftstreck har rättats. Tonart och tonartsförtecken skiljs åt i objektetiketter och felmeddelanden. Klingande tonhöjd används enligt handbokens term och transponeringsdialogens val har förtydligats. Avståndsinställningar skiljer klav från tonartsförtecken. Septim och intervallriktningarna ovanför/nedanför är nu konsekventa mellan menyer och egenskaper. Punkterade notvärden och nothuvudets notvärde anges tydligare. Intervallnamnet unison har ersatts med den svenska termen prim; intervallriktningar skrivs konsekvent som ovanför/nedanför. Ackordsymbolernas basnotskala och tilläggsinställningar har förtydligats. MIDI-importfraser, bildformatet Bitmapp, notpunktens position, synlighet för tillfälliga förtecken och klammeretiketter, radavstånd och noternas sidmarginaler och importfelmeddelanden, diagnostikkommandot för tillgänglighetsträdet, kortkommandobekräftelser, konsekventa positionsval och felaktiga pronomen i partiturfelmeddelanden, integritetspolicy, notpunkter och korta svenska åtgärdsnamn har språkgranskats. Korrigerade även en felöversatt gitarrdykningsposition i tabulatur, pluralhanteringen för valda system, avståndet mellan notrader i ackolad och svensk hjälptext för tabulatur och typsnitt; MNX-felmeddelandets skiljetecken och formulering förbättrades.

Denna fortsatta genomgång har ändrat ytterligare 119 strängar (84 i huvudkatalogen och 35 i instrumentkatalogen). Snapshotdiffen har räknats om med Qt-pluralformerna normaliserade och XML-indrag bortfiltrerat. Den tidigare summan 1 324 var felaktig eftersom jämförelsen räknade formatändringar i XML som textändringar och missade vissa pluralformsändringar; den verifierade totalsumman är 1 160.

Se `*-transifex-diff-latest.json` för ändringslistan och `review-report.json` för kontrollresultaten.

## Validering

- `musescore_sv.ts`: 7 425 meddelanden, 0 tomma/unfinished; Qt `lrelease` var inte tillgängligt i denna inkrementella granskning; tidigare snapshotkontroll kompilerade 7 425 översättningar. l10n-lint: 0 fel, 34 varningar. svlang: 0 anglicismträffar; dess 10 skrivregelträffar gäller avsiktliga dynamiksymboler som `ppp` och `fff`.
- `instruments_sv.ts`: 3 171 meddelanden, 0 tomma/unfinished; Qt `lrelease` var inte tillgängligt i denna inkrementella granskning; tidigare snapshotkontroll kompilerade 3 171 översättningar. l10n-lint: 0 fel, 233 varningar. svlang: 0 anglicismträffar och 0 skrivregelfel.
- Totalt har 1 160 översättningar ändrats jämfört med det sparade Transifex-snapshotet (871 i huvudkatalogen och 289 i instrumentkatalogen). Antalet har räknats om från käll-/kontextnycklar och Qt-pluralformer, utan att räkna XML-indrag som ändringar. 267 l10n-lint-varningar är främst interpunktionsskillnader och tekniska instrument-/notationsetiketter; de är separerade från felräkningen och kan granskas i JSON-rapporterna.

Se `review-report.json`, `musescore-terminology-audit.json`, `*-lint-latest*.json` och `*-svlang-latest.json` för resultat.

## Kvarvarande granskningsarbete

`english-identical-current-review.json` listar strängar där måltexten fortfarande är identisk med engelska. Listan har räknats om efter den senaste granskningen. Den innehåller nu 1463 kandidater. Många är musiktermer, egennamn eller tonbeteckningar; listan är en granskningskö och inte en felräkning.

## Inskickning

Inte uppladdat till MuseScore/Transifex. Denna katalog är en lokal granskningskopia. Granskningen fortsätter; filerna har inte laddats upp till MuseScore/Transifex.
