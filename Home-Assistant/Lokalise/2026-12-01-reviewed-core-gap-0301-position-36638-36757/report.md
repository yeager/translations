# Home Assistant Core – granskning 0301

- **Datum:** 2026-12-01
- **Lokalise-index:** 36 638–36 757; 120/120 poster radgranskade.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 119 direkta aktuella källmatchningar; 1 delad referensnyckel liveverifierad. Historikspår hittades för alla 120 poster.
- **Historik:** föregående kanoniska rot-TMX innehöll alla 120 strängar och samtliga käll-/målpar stämde med live-Lokalise vid granskningens början. Därför lades inga dubbla TUs till.
- **Lokalise:** 14 språk- och termrättelser sparade och API-lästa tillbaka.
- **QA:** 0 tomma mål; 0 pluralnycklar; 0 platshållaravvikelser; alla 120 har is_unverified=false; referensägaren matchar live-API.
- **Verktyg:** svlang 0.3.1 hittade inga skrivregelfel eller svengelska. Hunspell-SV:s två ordböcker och 22 tester verifierar spritskaka med böjningar. FOSS-ordlistan bekräftar MQTT-ämne och har fått termerna svängning, Spritskakor och Petit-chouer med källspårning. Ingen release gjord.
- **TMX:** kanonisk fil uppdaterad direkt i swedish-tm-roten; 64 457 unika TU validerar. Alla 23 HA/MA-TMX-filer ligger direkt i reporoten; 0 i undermappar. SHA-256: `1eeedddcc760b56ff0c18f2316d0454caeae4252319618526d726b99633c1452`.
- **Lokalise-granskningsflagga:** is_reviewed=true ändrades inte i denna batch. Föregående batch fick HTTP 403 vid försök att ändra status; innehållet är sparat och verifierat, och is_unverified=false.
- **Kvarstående:** två engelska källstavfel (hazlenut och Tart flambè) bör rättas separat. Ingen svensk nyckel behöver källmappas.
- **Fortsättning:** nästa position är 36 758. Core-granskningen pågår; inte klar.

Se [radrapport](rows.md), [live-läsning](live-readback.json), [ändringsläsning](changes-readback.json), [referenser](reference-owners-readback.json), [källmappningar](current-source-alias-readback.json), [historikjämförelse](historical-differences.json), [TMX-täckning](previous-tmx-coverage.json), [uppföljningar](followups.md), [verktygskontroller](tool-validation.md), [API-slutläsning](final-readback.json) och [statusbehörighetsnotering](review-flag-blocked.json).
