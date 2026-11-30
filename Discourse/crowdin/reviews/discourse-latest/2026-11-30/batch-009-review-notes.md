# Discourse Core `latest` — batch 009

Granskad 2026-11-30 mot Crowdin projekt 4, gren 785, fil 2644 (Concord-temat). Innan uppladdningen hämtades källtext, sammanhang och aktuella svenska översättningar på nytt via API. Förkontrollen verifierade samtliga 67 berörda strängar; inga mänskliga översättningar hade tillkommit. Crowdin QA kördes före uppladdning.

## Resultat

- 63 oöversatta strängar översattes och skickades in som svenska förslag.
- 24 nyanlända TM-förslag granskades manuellt: 20 behölls oförändrade och 4 rättades och skickades in som förslag.
- Rättelser: `Link copied` → `Länken har kopierats`, `Privacy` → `Sekretess`, `Online` → `Anslutna`, `Offline` → `Inte anslutna`.
- Alla 67 inskickade formulär lästes tillbaka från Crowdin och verifierades. Antalet godkännanden före och efter är 0; inga förslag godkändes automatiskt.
- Slutstatus för grenen: 404/404 fraser och 2 736/2 736 ord översatta, 0 godkända. QA: 386 godkända, 18 misslyckade av 404 kontroller. Före batchen var läget 341/404 fraser, 0 godkända och 15 misslyckade QA-kontroller.

## Validering och undantag

De 63 nya strängarna validerades med `msgfmt`, `l10n-lint`, `svlang` (svengelska och skrivregler), svensk Hunspell, Crowdin QA samt egna kontroller för platshållare, radbrytningar och tre identiska bokstäver i följd. `l10n-lint`, båda `svlang`-kontrollerna och anpassade kontroller passerade utan fel. Hunspell flaggade också engelska nyckeln `name` i den bevarade platshållaren `%{name}`. Crowdin QA flaggade `Discourse` (produktnamn), `voice` (ett oförändrat typvärde i gränssnittet) och `emojier`. `Emojier` är korrekt svensk pluralform enligt [Isofs Frågelåda](https://frageladan.isof.se/faqs/30678); de övriga två lämnas oförändrade avsiktligt. De 24 redan maskinöversatta strängarna kontrollerades separat med `l10n-lint` och båda `svlang`-kontrollerna utan fel. Hunspell flaggade endast `name` inne i platshållaren `%{name}`; platshållaren bevaras exakt.

## Filer

- `batch-009-reviewed.po` och `batch-009-source.pot`: granskade nya texter och källformat.
- `batch-009-proposed.json`: 63 nya förslag och 4 rättelser.
- `batch-009-existing-decisions.json`: beslut för de 24 TM-förslagen.
- `batch-009-post-upload-verification.json`, `batch-009-post-upload-approvals.json`: API-kvittenser och kontroll av oförändrade godkännanden.
- `../../../../original/batches/discourse-latest-current-20261130/progress-after-batch-009.json`: aktuell Crowdin-progress efter batchen.

Crowdin QA-förkontrollens tre flaggor och alla filer för verktygsresultat ligger i samma katalog. QA-flaggor kräver inte att förslagen godkänns; samtliga förslag lämnades ogranskade för godkännande.
