# Home Assistant Core – granskning 0299

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 398–36 517; 120/120 strängar radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 83 direkta matchningar; 24 referensnycklar liveverifierade mot 19 ägare; 11 äldre källvägar mappade till aktuella identiska källor/ägare; 2 saknar direkt motsvarighet i aktuell checkout.
- **Historik:** tidigare rapportspår identifierades för 120/120. Föregående rot-TMX täckte 107/120; 23 tidigare värden skilde sig från aktuell Lokalise-text och 13 poster saknades före denna granskning.
- **Lokalise:** 22 rättelser sparade och API-lästa tillbaka; alla 120 uppdaterades/lästes tillbaka och granskades i denna session. Korrigeringarna omfattar MQTT-terminologin `topic` → `ämne`, statusämne, ”Inställningar för position”, knapphändelsen ”Långt tryck” och Matter PIN-kodslängder.
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har `is_unverified=false`; alla referenser stämmer med live-ägare.
- **Lokalise-statusflagga:** försöket att sätta `is_reviewed=true` returnerade HTTP 403 (`No permission to update translation status`); flaggan kunde inte ändras. Textinnehåll är däremot sparat och API-läst tillbaka.
- **TMX:** filen uppdaterades i `swedish-tm`-roten; 64 432 TU validerar, utan duplicerade ID:n. Alla 23 HA/MA-TMX-filer ligger direkt i reporoten, inga i undermappar. SHA-256: `8bd3478c2cc0465dfd5494340ef388a7cc18f9827313a0fd66fc55e1dac5d4af`.
- **Kvarstående:** två Matter PIN-kodslängdskällor finns inte i den pinnade Core-källan och saknar exakt alias; de är granskade från fältbetydelsen men behöver källmappas. Inga övriga blockerande översättningsfrågor.
- **Fortsättning:** nästa position är 36 518. Core-granskningen pågår och är inte färdig.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [källmappningar](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json), [uppföljningar](followups.md), [verktygskontroller](tool-validation.md), [API-slutläsning](final-readback.json) och [statusbehörighetsfel](review-flag-blocked.json).
