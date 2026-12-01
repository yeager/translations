# Home Assistant Core – batch 0320

Radgranskning av Lokalise-positionerna **38 918–39 037**. Aktuell Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`; historisk källa `aea39133d0e^`.

- 120/120 rader granskades; samtliga hade tidigare rapportspår.
- Alla 120 engelska källtexter matchar exakt äldre Alexa `strings.json`. Ljud- och kategorinycklarna saknas efter upstream-ändringen `aea39133d0e`; de är historiska Lokalise-poster, inte aktuell Core-funktion. 0 olösta källvägar.
- 7 svenska etiketter förbättrades, sparades i Lokalise och lästes tillbaka via API. 0 tomma, pluralnycklar, platshållaravvikelser eller `is_unverified=true`.
- Home Assistant-TMX uppdaterades retroaktivt för de sju korrigeringarna och validerar med 64 480 enheter; alla TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv kompletterades med `pipsignaler` och `studsljud`; 22 tester passerade. Ingen release skapades.

Nästa Lokalise-position: **39 038**. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [källhistorik](current-source-and-history-audit.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [TMX-manifest](tmx-manifest.json) och [verktygsbedömning](tool-assessment.md).
