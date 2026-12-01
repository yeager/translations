# Home Assistant Core – batch 0318

Radgranskning av Lokalise-positionerna **38 678–38 797** mot aktuell Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca` och källhistorik.

- 120/120 rader granskades; samtliga 120 hade tidigare rapportspår.
- Källstatus: 6 direkta aktuella träffar, 16 aktuella referenser, 84 historiska exakta källmatchningar och 14 historiska referensalias. Alla saknade gamla sökvägar kunde därmed redas ut; 0 olösta källvägar.
- 30 referensanvändningar jämfördes med liveägare; 0 återstående målkonflikter. Två inaktuella mål korrigerades och sparades i Lokalise: `shade` → `Rullgardin`, `shutter` → `Fönsterlucka`.
- Den redan korrekta Template-beskrivningen på position 38 678 var markerad `unverified`; API-flaggan sattes till verifierad och lästes tillbaka. Slutlig API-avläsning: 120 icke-tomma, 0 pluralnycklar, 0 platshållarfel och 0 `is_unverified=true`.
- Alexa-ljudlistans gamla 84 etiketter granskades mot exakt upstream-källtext före bytet; de ligger kvar som historiska Lokalise-poster men finns inte i nuvarande Core-ljudlista. 14 äldre Template-vägar jämfördes mot nuvarande kanoniska delade etiketter.
- Home Assistant-minnet uppdaterades retroaktivt för de två korrigerade referensmålen. Kanonisk TMX validerar med 64 480 enheter och ligger i `swedish-tm`-rot.
- Ingen Hunspell-release skapades.

Nästa Lokalise-position: **38 798**. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [källhistorik](current-source-and-history-audit.json), [referenskontroller](reference-checks.json), [källvägar](source-path-follow-ups.md), [ändrings-readback](changes-readback.json), [TMX-manifest](tmx-manifest.json) och [verktygsbedömning](tool-assessment.md).
