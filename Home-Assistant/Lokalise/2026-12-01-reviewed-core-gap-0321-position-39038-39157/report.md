# Home Assistant Core – batch 0321

Radgranskning av Lokalise-positionerna **39 038–39 157**. Aktuell Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`; historisk källa `aea39133d0e^`.

- 120/120 rader granskades; samtliga hade tidigare rapportspår.
- Alla 120 engelska källtexter matchar exakt äldre Alexa `strings.json`. De gamla ljud-/kategorinycklarna saknas efter upstream-ändringen `aea39133d0e`; de är historiska Lokalise-poster, inte aktuell Core-funktion. 0 olösta källvägar.
- 3 måltexter korrigerades och sparades i Lokalise via API: `Griffen` → `Gripar`, `Rotary Rings` → `Ringningar från telefoner med nummerskiva`, `Åror och båt` → `Åror och båtar`. 0 tomma, pluralnycklar, platshållarfel eller `is_unverified=true`.
- Home Assistant-TMX uppdaterades retroaktivt för de tre korrigeringarna och validerar med 64 480 enheter; alla TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv kompletterades med `rumstoner` och `telefonpip`; 22 tester passerade. Ingen release skapades.

Nästa Lokalise-position: **39 158**. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [källhistorik](current-source-and-history-audit.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [TMX-manifest](tmx-manifest.json) och [verktygsbedömning](tool-assessment.md).
