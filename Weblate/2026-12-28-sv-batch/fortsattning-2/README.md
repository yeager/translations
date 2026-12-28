# Fortsatt svensk lokalisering

## CurveMole
Qt-katalogen återlästes från Weblate med 2 150 av 2 150 översatta. Den lokala TS-filen kompilerades med lrelease6. L10n-lint rapporterade 0 fel och 37 varningar, bland annat om konsekvens och identiska käll- och måltexter. Hunspell, svlang, svensk terminologibank och översättningsminne användes som stöd. Sex lokala formuleringar skiljer sig från Weblate eftersom befintliga översättningar bevarades vid import. Se återläsningskontrollen. Fullständig språklig granskning av externa medverkandes texter har inte gjorts.

## NeoDB och openExpress
199 språknamn respektive 35 aktivitetsnamn förbereddes och importerades. Weblate accepterade 196 respektive 35 nya strängar. Tre befintliga NeoDB-strängar lämnades orörda. Språknamnen utgår från CLDR och systemets ISO-översättningar, med manuella kompletteringar.

## Gameplane och Darktable
Gameplanes tre modulöversättningar förbereddes lokalt, sammanlagt 242 källposter. Skapande av svenska nekades med HTTP 403. Darktables granskade fil från 2026-12-22 verifierades mot Git-blob a8989052ecaf846017b5e97bf0b41c9e3c9e53e1 och kontrollerades med msgfmt och l10n-lint. Även där nekades skapande av svenska med HTTP 403. Ingen av dessa filer har skickats till Weblate.

## Övriga projekt
goal-live-status.json innehåller en tidigare inventering av samtliga komponenter. Antal är en ögonblicksbild före de senaste importerna. blocked-source-status.json redovisar hämtning av källmaterial för komponenter som inte gick att aktivera. Scanopy kräver uttryckligt CLA-godkännande. Avtal accepterades inte. Flera andra projekt är fortfarande delvis översatta eller saknar svenska. Lokala maskinutkast är inte färdiggranskade och har inte importerats som färdiga översättningar.
