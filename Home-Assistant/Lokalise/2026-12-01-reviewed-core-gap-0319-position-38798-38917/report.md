# Home Assistant Core – batch 0319

Radgranskning av Lokalise-positionerna **38 798–38 917**. Intervallrevision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`; historisk källrevision `aea39133d0e^`.

- 120/120 rader granskades; alla hade tidigare rapportspår.
- Alla 120 engelska källtexter matchar exakt äldre Alexa `strings.json`. De gamla ljudalternativen togs bort i upstream-ändringen `aea39133d0e`; de är historiska Lokalise-poster, inte aktuell Core-funktion. 0 olösta källvägar.
- 8 svenska ljudetiketter förbättrades, sparades i Lokalise och lästes tillbaka via API. 0 tomma, pluralnycklar, platshållaravvikelser eller `is_unverified=true`.
- Home Assistant-TMX uppdaterades retroaktivt för de åtta korrigeringarna och validerar med 64 480 enheter; samtliga TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv kompletterades med `pipsignal`; 22 tester passerade. Ingen release skapades.

Nästa Lokalise-position: **38 918**. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [källhistorik](current-source-and-history-audit.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [TMX-manifest](tmx-manifest.json) och [verktygsbedömning](tool-assessment.md).
