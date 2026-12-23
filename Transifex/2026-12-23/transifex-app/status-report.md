# Transifex App — svensk l10n-status

Datum: 2026-12-23  
Projekt/resurs: `o:transifex:p:transifex-app:r:transifex-app`  
Språk: svenska (`sv`)

## Aktivitet och omfattning

Transifex App är en egen, proprietär SaaS-produkt. Projektet har ingen publik källkods- eller releaseadress i Transifex API, så någon publik versionsrelease kunde inte verifieras. Den svenska resursen ändrades senast 2026-12-22 17:32 UTC och är aktiv.

Före ändringarna: 8 390 av 8 390 strängar översatta, 0 oöversatta, 286 markerade som granskade. Efter ändringarna: 8 390 av 8 390 översatta, 0 oöversatta, 280 markerade som granskade. Transifex nollställde granskningsstatus för ändrade mål; de 13 ändrade översättningarna behöver därför granskas av en separat granskare.

## Ändringar

Rättade 13 befintliga strängar. Inga nya strängar tillkom i den här granskningen; de två strängar som tillkom 2026-12-22 var redan översatta och verifierade. Ändringarna återställer saknade radbrytningar och gränsblanksteg, återställer fetstil kring publiceringsåtgärden, förbättrar några formuleringar och använder `premiuminsticksmoduler`. Alla 13 API-resultat lästes tillbaka och matchar granskad text exakt.

## Validering

- PO-delta: 13 strängar, `l10n-lint` utan `--gtk`: 0 fel, 0 varningar.
- Full katalog: 8 390 strängar; `msgfmt --check --check-format` passerar. `l10n-lint` rapporterar en kvarvarande HTML-taggsavvikelse i en oförändrad källsträng samt 65 varningar som inte kommer från denna ändringsmängd.
- Kvarvarande linterfel: källan för ID `5000acca185e645ae510108b7bcd8524` innehåller `<a {styles}>Editing source strings<a>` (öppnande `<a>` där en avslutande `</a>` väntas). Den befintliga svenska översättningen stänger länken korrekt. Felet ligger i källan; vi återinförde inte trasig HTML.
- `svlang check`: 10/10; inga skrivregelfel. Ovanliga ord dokumenterade: produktnamnen Transifex, Lionbridge och OnDemand samt det giltiga sammansatta ordet `applokalisering`.
- `hunspell-sv`: inga olistade fel i ändringsmängden; samma fyra undantag som ovan.
- Egna jämförelser i ändringsmängden: 0 avvikelser i platshållare, pluralnycklar, markup, radbrytningar, URL:er och ampersand/acceleratorer.
- Projektets Transifex-glossary innehåller 540 källtermer men inga svenska termöversättningar. Därför fanns ingen svensk TBX-termkatalog att jämföra mot.

## Filer

`original-api-snapshot.json` är fullständig API-snapshot före ändringarna. `original-current.sv.po`, `reviewed-current.sv.po`, `delta-13.sv.po`, `reviewed.diff`, `changes.json` och `review-decisions.json` sparar källäge, granskad fil och exakt delta. QA-utdata och API-läsback finns bredvid.
