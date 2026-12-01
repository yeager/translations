# Home Assistant Core – granskning 0293

- **Datum:** 2026-12-01
- **Lokalise-index:** 35 678–35 797; 120/120 poster radgranskade. Fullständig nyckelordning har 77 969 nycklar, varav 77 949 aktiva och 20 arkiverade.
- **Aktuell Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Källutfall:** 108 aktuella källmatchningar och 12 referensanvändningar. Samtliga referenser verifierades live mot 8 ägare (12/12 matchar efter uppdatering).
- **Historik:** tidigare rapportspår hittades för 120/120. Mot 26 novembers TMX-snapshot: 0 värdeskillnader bland befintliga poster; en nyckel saknades där (`component::teslemetry::entity::sensor::tpms_hard_warnings::name`).
- **Lokalise:** 19 rättelser skickades via API och lästes tillbaka, inklusive terminologi för växelriktare, Tesla Forward Collision Warning-kategorier, klimatfläktar, däcktrycksvarningar, Teslas produktstavning Powershare och en OPower-förklaring. Se [radrapport](rows.md) för fullständiga nycklar, före/efter-värden och motiveringar.
- **Kvalitetskontroller:** tomma mål 0; pluralnycklar 0; platshållaravvikelser 0; `is_unverified=false` för alla 120 efter granskning.
- **TMX:** `sv-home-assistant-core-lokalise-verified-canonical-2026-12-01.tmx` i roten av `yeager/swedish-tm`, 64 402 TU, 19 uppdaterade/tillagda värden, SHA-256 `05d5d5779d5f231804a58aa054ff2bf5383d5a54833e79e2feb629c4c206b980`, commit `50262e2e`. Alla HA/MA TMX-filer ligger direkt i reporoten.
- **Nya nycklar:** en komplett API-refresh hittade 42 nya nycklar längst bak i listan; inga positioner i denna batch flyttades. Nycklarna ligger kvar i kön efter aktuell genomgång.
- **Fortsättning:** nästa position är 35 798. Indexpositioner är inte kvarvarande antal granskade strängar; arbetet fortsätter.

## Källor för beslut

- [Tesla Fleet API – Available Data](https://developer.tesla.com/docs/fleet-api/fleet-telemetry/available-data): hard/soft TPMS-varningar och telemetrikategorier.
- [Tesla Powershare](https://www.tesla.com/support/powershare): officiell stavning.
- Tesla [Model Y Owner’s Manual](https://www.tesla.com/ownersmanual/modely/en_gb/Owners_Manual.pdf#page=110): Forward Collision Sensitivity-värdena.
- [Danfoss – svensk manual](https://assets.danfoss.com/documents/latest/515054/AI497539784669sv-000101.pdf): växelriktare/kylflänsterminologi.

Se även [historikjämförelse](historical-differences.json), [live-läsning](live-readback.json), [referensägarens livevärden](reference-owners-readback.json), [uppföljningar](followups.md) och [verktygskontroller](tool-validation.md).
