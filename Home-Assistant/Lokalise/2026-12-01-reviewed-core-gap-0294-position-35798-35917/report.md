# Home Assistant Core – granskning 0294

- **Datum:** 2026-12-01
- **Lokalise-index:** 35 798–35 917, 120/120 poster radgranskade.
- **Aktuell Core-revision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 45 direkta källmatchningar, 38 referensanvändningar och 37 äldre sökvägar mappade till aktuella Core-fält med identisk engelsk text. Samtliga 37 alias verifierades mot liveöversättningar.
- **Historik:** tidigare rapportspår för 120/120. Mot 26 november-snapshoten: 37 nycklar saknades och 2 värden avvek; en Z-Wave-titel var redan rättad i batch 0284 och en delad Zimi-feltext korrigerades retroaktivt här. Mot föregående 1 december-TMX fanns 82/120 rader, 0 värdemissmatchar och 38 saknades.
- **Lokalise:** 13 ändringar i intervallet sparades och lästes tillbaka, plus en retroaktiv ändring av ägaren `common::config_flow::error::invalid_host`. Totalt 14 translationer ändrade. 38/38 referenser matchar efteråt.
- **Kvalitetskontroller:** tomma mål 0; pluralnycklar 0; platshållaravvikelser 0; alla 120 har `is_unverified=false`.
- **TMX:** root-filen `sv-home-assistant-core-lokalise-verified-canonical-2026-12-01.tmx` har 64 409 enheter efter deduplicering. 14 berörda nycklar spåras med livevärden; 7 befintliga enheter uppdaterades och 7 tillkom. SHA-256 `d8e3d8f5bbf1d9fa724aedab5be91b2a67399575c2054ec6986aef9de8faeaff`. Alla HA/MA TMX-filer ligger direkt i `swedish-tm`-roten.
- **Verktygsfix:** TMX-validatorn saknade den redan använda statusen `reviewed-historical-lokalise-source`; den accepterar nu statusen och validerar filen. Ingen release gjordes.
- **Nya nycklar:** indexet innehåller 77 969 nycklar totalt (77 949 aktiva). 42 nytillkomna nycklar ligger sist i granskningskön.
- **Fortsättning:** nästa position är 35 918; Core-granskningen fortsätter.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referensägare](reference-owners-readback.json), [aliasverifiering](source-alias-validation.json), [historikjämförelse](historical-differences.json), [tidigare TMX-täckning](previous-tmx-coverage.json), [uppföljningar](followups.md) och [verktygskontroller](tool-validation.md).
