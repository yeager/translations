# FocusWriter — svensk Transifex-granskning

- Senaste utgåva kontrollerad: FocusWriter 1.9.1, juli 2026 ([versionslista](https://download.org/windows/focuswriter/versions)).
- Resource scope: 442 strängar i `description` och `release`.
- 419 rader granskade (19 tidigare API-readback-verifierade och 400 radgranskade i batch 001–008); 23 återstår.
- Tjugofyra korrigeringar i batch 001–008 lästes tillbaka från Transifex. Föregående granskningens readbacks behålls i ursprungliga batchfiler.
- QA för batch 001: l10n-lint 0 fel/varningar; svlang skrivregler och svengelska utan träffar. Hunspell-träffar gäller produktnamn, kod och formatvariabler.
- Batch 001 rättade Qt-formatplatshållarna `%L1%` i procentvisningarna; de ska behålla formatkoden intakt.

Se `review-progress.json`, `reviewed-rows.json`, `review-batch-001-readback.json` och batchens QA-filer för detaljer.
