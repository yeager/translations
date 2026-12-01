# Home Assistant Core – granskning 0300

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 518–36 637; 120/120 poster radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 79 direkta aktuella källmatchningar; 18 referensnycklar liveverifierade; 18 historiska Amazon Devices-nycklar mappade till exakt samma aktuella Alexa Devices-/common-källa; 5 saknar säker aktuell källmotsvarighet.
- **Historik:** historikspår hittades för alla 120 poster. Föregående rot-TMX innehöll 95/120; 4 måltexter avvek från live-Lokalise och 25 poster saknades. Alla 120 finns nu i TMX med aktuell readback.
- **Lokalise:** 35 språk- och termrättelser samt 3 synkroniseringar mot exakt referensägare sparade och API-lästa tillbaka (38 uppdaterade mål).
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har is_unverified=false; alla referenser och aliasägare jämfördes med live-API.
- **Verktyg:** svlang 0.3.1 hittade inga skrivregelfel eller svengelska. Hunspell-SV flaggade endast namn/identifierare och bokstavliga payload-/mallvärden. FOSS-terminologin bekräftade MQTT topic → MQTT-ämne; en kontextspecifik post Oscillation → svängning har lagts till i lokal HA-ordlista och validerats i CSV/TBX. Ingen release gjord.
- **TMX:** kanonisk fil uppdaterad direkt i swedish-tm-roten; 64 457 unika TU validerar. Alla 23 HA/MA-TMX-filer ligger direkt i reporoten; 0 i undermappar. SHA-256: `0095ef9957c17c9a23abbdcba1a82c9212478bd1b2d76ad7f11274404bb6c71c`.
- **Lokalise-granskningsflagga:** is_reviewed=true ändrades inte i denna batch. Föregående batch fick HTTP 403 vid försök att ändra status; innehållet är sparat och verifierat, och is_unverified=false.
- **Kvarstående:** fem äldre land-/Bluetooth-poster behöver källmappas. En engelsk källfras har dessutom grammatikfel, dokumenterat separat.
- **Fortsättning:** nästa position är 36 638. Core-granskningen pågår; inte klar.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [källmappningar](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json), [uppföljningar](followups.md), [verktygskontroller](tool-validation.md), [API-slutläsning](final-readback.json) och [statusbehörighetsnotering](review-flag-blocked.json).
