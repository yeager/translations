# Home Assistant Core – granskning 0297

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 158–36 277; 120/120 poster radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 76 direkta matchningar; 30 referensanvändningar liveverifierade mot 29 unika externa/återanvända ägare; 3 äldre väljarnycklar mappade exakt till sensorernas `reactive_energy`-etikett; 3 SmartThings-lägeskoder mappade semantiskt via aktuell Core-kod till canonical lägen; 8 historiska SmartThings-varningsnycklar saknar aktuell Core-källa.
- **Historik:** tidigare rapportspår identifierades för 120/120. Föregående canonical TMX täckte 108/120; 12 saknades.
- **Lokalise:** 8 korrigeringar sparade och API-lästa tillbaka. Dessa omfattar 1 Squeezebox-synkgruppstext, 3 SmartThings-lägen (`force`→`Hög efterfrågan`, `power`→`Prestanda`, `standard`→`Värmepump`) och 4 DHW-varningsbeskrivningar där `water heater` återges som varmvattenberedare.
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har `is_unverified=false`. Referenser 30/30 matchar live-ägare.
- **TMX:** root-filen innehåller 64,419 TU; åtta ändringar uppdaterades/tillades; SHA-256 `bc25a15012251ffd88028536e40b6df0fd7dedb65d05744c222ba9da5848aeed`. Alla HA/MA-TMX-filer ligger direkt i reporoten.
- **Uppföljning:** de 8 SmartThings-varningarna är historiska nycklar som saknas i den granskade Core-källrevisionen; inga öppna terminologifrågor kvar efter jämförelse med text och aktuell kod.
- **Fortsättning:** nästa position är 36 278; Core-granskningen pågår.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [källmappningar](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json) [uppföljningar](followups.md) och [verktygskontroller](tool-validation.md).
