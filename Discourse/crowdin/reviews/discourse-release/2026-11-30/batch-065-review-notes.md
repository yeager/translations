# Discourse Core `release` — batch 065

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Aktuella källtexter, sammanhang och svenska översättningar hämtades via API före arbetet. Alla åtta kandidater var fortfarande oöversatta och källtexten oförändrad.

## Resultat

- 8 svenska förslag skickades in och lästes tillbaka med exakt måltext.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release` gick från 13 110 till 13 118 av 21 503 översatta fraser; 6 339 godkända före och efter. Ord: 78 352 → 78 379 av 145 569. QA: 589 → 590 misslyckade kontroller.

## Terminologi och kvalitet

Konsistensen för `Posts` → `Inlägg`, `Topics` → `Ämnen` och `Whisper` → `Viska` verifierades med aktuella mänskliga Crowdin-översättningar. `swedish-tm` gav inga exakta källträffar; inga automatiska förslag användes. `Most liked` översattes med `Flest gillningar`, vilket följer befintlig Discourse-terminologi.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och anpassad kontroll av upprepade bokstäver passerade. Hunspell och Crowdin QA flaggade `gillningar`, men termen är etablerad i Discourse och stöds av live-översättningen av `Likes`. Crowdin efterkontroll flaggade dessutom åtta identiska målfraser i andra strängar; varje formulering bedömdes mot sin egen kontext och lämnades som förslag utan godkännande.

## Underlag

Aktuella källor/översättningar, granskad PO/POT, diff, terminologikontroll, QA-resultat, verktygsresultat, API-kvitton och progress finns i samma katalog. Progress efter batchen finns även i `original/batches/discourse-release-current-20261130/`.
