# Discourse Core `release` — batch 068

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Aktuell källtext, kontext och översättningsstatus hämtades via API innan arbetet. Samtliga 30 MCP-feltexter var fortfarande oöversatta och källtexten oförändrad.

## Resultat

- 30 svenska förslag skickades in och verifierades genom återläsning av samtliga 30 strängar.
- Filens 2 310 godkännanden förblev oförändrade. Inget förslag godkändes.
- Core `release`: 13 176 → 13 206 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 78 755 → 78 943 av 145 569. QA: 596 → 607 misslyckade kontroller.

## Terminologi och kontroller

Live-Crowdin-terminologi bekräftade `Review queue` → `Granskningskö`, `Make Personal Message` → `Skapa personligt meddelande` och `New personal message draft` → `Nytt utkast för personligt meddelande`. Därför används `granskningskön` och `personligt meddelande` i feltexterna. `swedish-tm` gav inga exakta källträffar.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt anpassade kontroller för `%{fields}`, API-literalvärden och tre identiska bokstäver passerade. Hunspell och Crowdin QA flaggade `filtered`, `granskningskön`, `base64-data`, `fjärr-URL` och platshållarens fältnamn `fields`. De bevaras för att återge API-värden och Discourse-termen `granskningskö`; `%{fields}` är en oförändrad platshållare. QA-flaggorna dokumenteras i maskinläsbar form.

Efterkontrollen visade också 30 identiska måltexter i andra strängar. Varje text lämnades som förslag, utan att godkännas.

## Underlag

Källsnapshot, granskad PO/POT, diff, term- och TM-kontroller, QA-resultat, verktygsutdata, API-kvitton och progress finns i samma katalog. Progress efter batchen finns också i `original/batches/discourse-release-current-20261130/`.
