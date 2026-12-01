# Home Assistant Core – granskning 0292

- **Datum:** 2026-12-01
- **Lokalise-index:** 35 558–35 677, 120/120 poster radgranskade
- **Aktuell Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`
- **Källutfall:** 81 direkta matchningar, 35 referenser, 4 äldre Teslemetry-sökvägar utan exakt aktiv källnod. Alla fyra historiska `unavailable`-vägar verifierades mot aktuell ägare `component::teslemetry::common::unavailable`.
- **Historik:** tidigare rapportspår hittades för 120/120. Jämförelse mot TMX-snapshot 2026-11-26: 0 värdeskillnader; 5 nycklar fanns inte i snapshoten.
- **Lokalise:** 25 ändringar inom intervallet och en retroaktiv ägarrättelse (`component::teslemetry::common::abort`) sparades via API och lästes tillbaka. Ändringarna gäller “Weld” → “Fastsvetsade kontaktorer”, 20 Teslemetry-sensorbeskrivningar som använder växelriktare, och statusvärdet “Abort” → “Avbrott” i gemensamt mål och fyra referensnycklar.
- **Referenser:** 35/35 värden matchar live-mål; 20 unika referensmål inom intervallet kontrollerades, plus aktivt `unavailable`-mål.
- **Kvalitetskontroller:** tomma mål 0; pluralnycklar 0; platshållaravvikelser 0; `is_unverified=false` för samtliga 120.
- **TMX:** `sv-home-assistant-core-lokalise-verified-canonical-2026-12-01.tmx` har 64 401 TU; 26 ändrade eller tillagda segment; SHA-256 `7697e56700b206657a29c0a41b8457e8c196b7a00ba3582567de8c6105b9aa9c`. Filen ligger i `swedish-tm`-rot. Samtliga sex HA/MA-TMX-filer i `main` ligger i roten; inga flyttar behövdes.
- **Verktyg:** `svlang skrivregler` och `svlang svengelska` gav inga träffar. `hunspell-sv` saknade `kylflänstemperatur`; ordet lades till i båda ordböckerna och regressionsexemplen, och fyra böjningsformer verifierades. Ingen ny verktygsrelease skapades.

## Ändringar

Se [`rows.md`](rows.md) för alla 120 fullständiga nycklar, befintlig text, granskad text och beslut. Maskinläsbara fullständiga data finns i [`review-rows.json`](review-rows.json), med API-readback i [`live-readback.json`](live-readback.json), ägarvärden i [`reference-owners-readback.json`](reference-owners-readback.json) och historik i [`historical-differences.json`](historical-differences.json).

## Osäkerhet och uppföljning

`component::teslemetry::entity::sensor::bms_state::state::weld` är översatt till “Fastsvetsade kontaktorer”. HA-källan innehåller endast enumvärdet `Weld`; tolkningen är kontextuell och bygger på BMS-varningsbeskrivning om fastsvetsade kontaktorer. Följ upp mot en officiell Tesla-diagnostikkälla om den blir tillgänglig. Övriga referensmål matchade live; de fyra äldre `unavailable`-vägarna är dokumenterade alias till ett verifierat aktivt mål.

## Fortsättning

Nästa granskningsposition är **35 678** i indexet som uppdaterades 2026-12-01. Positionsnumret är inte antalet återstående ogranskade nycklar. Core-granskningen fortsätter.
