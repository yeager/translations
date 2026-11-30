# Discourse Core `release` — batch 064

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Källtext, sammanhang och aktuella svenska översättningar hämtades från API:t före arbetet. Alla 35 valda texter var fortfarande oöversatta och källtexten oförändrad. Gruppen innehåller filterhjälptexter för inlägg.

## Resultat

- 35 svenska förslag skickades in och lästes tillbaka med exakt måltext.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Progress för Core `release`: 13 075 → 13 110 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 78 144 → 78 352 av 145 569. QA: 585 → 589 misslyckade kontroller.

## Terminologi och validering

`Posts` → `Inlägg`, `Topics` → `Ämnen`, `Whisper` → `Viska` och befintlig beskrivning av moderatorviskningar kontrollerades mot aktuella mänskliga Crowdin-översättningar. `swedish-tm` hade inga exakta träffar på källfraserna; inga TM-förslag godtogs automatiskt. Hjälptexten för sökning i ämnen formulerades kort för att undvika den upprepade konstruktionen ”inlägg i ämnen vars inlägg”. `Whispers only` blev ”Endast viskningsinlägg”, i linje med etablerad Discourse-term.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna kontroller för oförändrade `YYYY-MM-DD`-format och tre identiska bokstäver passerade utan fel. Crowdin QA flaggade fyra `YYYY-MM-DD`-formatmasker; de är literalvärden ur källan och behölls exakt. Efter inlämning flaggades också att alla 35 förslag är identiska med andra svenska översättningar i separata strängar. De jämfördes med respektive kontext och lämnades som förslag utan att godkännas.

## Underlag

Aktuella källor/översättningar, granskad PO/POT, diff, TM- och termkontroller, QA-resultat, verktygsresultat, API-kvitton och progress finns i samma katalog. Progress efter batchen finns även i `original/batches/discourse-release-current-20261130/`.
