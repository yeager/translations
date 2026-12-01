# Home Assistant Core – granskning 0296

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 038–36 157; 120/120 poster radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 78 direkta matchningar, 16 referensanvändningar och 26 äldre källvägar. De 24 Miele-koderna mappades via aktuell `PlatePowerStep`-enum till aktuella canonical keys; 2 Fronius-nycklar speglar äldre, numera uppdelad entitetsetikett/MPPT-namn.
- **Historik:** tidigare rapportspår hittades för 120/120. Tidigare canonical TMX-täckning: 93/120; 27 saknades.
- **Lokalise:** tre Miele-översättningar rättades och API-lästes tillbaka: `Uppvärmning` → `Varmhållning` för källnyckel `...:::110` och `...:::220`; `Boost` → `Boost 2` för `...:::217`.
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har `is_unverified=false`. Referenser 16/16 matchar live-ägare.
- **TMX:** canonical root-fil uppdaterad med tre Miele-poster och dokumenterad källmappning; se `swedish-tm` root.
- **Uppföljning:** Fronius-källnycklarna saknas i aktuell Core-revision doordat entitetsnamnet nu delas upp. Semantiken är begriplig; UI-visning av kombinerad `DC current/voltage` + `MPPT {mppt_no}` kan kontrolleras vid senare källrevision.
- **Fortsättning:** nästa position är 36 158; Core-granskningen pågår.

Miele-kodernas samtliga 24→22 aktuella källnyckelmappningar finns i [enum-mappningen](miele-enum-mapping.json). Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [Miele-källmappning](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json) och [verktygskontroller](tool-validation.md).
