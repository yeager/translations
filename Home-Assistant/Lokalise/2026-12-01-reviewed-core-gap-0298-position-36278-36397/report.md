# Home Assistant Core – granskning 0298

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 278–36 397; 120/120 poster radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 88 direkta matchningar; 28 referensanvändningar liveverifierade mot 24 unika ägare; 2 Bosch Alarm-källvägar mappade exakt till Blink-källor; 2 äldre Rehlko-nycklar mappade till korrekta nuvarande `maintenance`-källor.
- **Historik:** tidigare rapportspår identifierades för 120/120. Föregående canonical TMX täckte 115/120; 5 saknades.
- **Lokalise:** 9 korrigeringar sparade och API-lästa tillbaka: “Full solar”, `API:t`, versalt `Supervisor`, tydligare säkerhetskopieringstitlar och generatorns provkörningstermer.
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har `is_unverified=false`. Referenser 28/28 matchar live-ägare.
- **TMX:** root-filen innehåller 64,419 TU; nio värden uppdaterade; SHA-256 `70899df3ffe1a78bc8d5d963009b87badc0b3a914f2893d91869860d9a0483e5`. Alla HA/MA-TMX-filer ligger direkt i reporoten.
- **Uppföljning:** två felstavade historiska Rehlko-källtexter (`maintainance`) är ersatta i aktuell Core med `maintenance`; ingen felstavning finns i den granskade källrevisionen. Inga öppna översättningsfrågor kvar.
- **Fortsättning:** nästa position är 36 398; Core-granskningen pågår.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [källmappningar](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json), [uppföljningar](followups.md) och [verktygskontroller](tool-validation.md).
