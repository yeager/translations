# Home Assistant Core – batch 0326

Radgranskning av Lokalise-positionerna **39 638–39 757** mot Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- **120/120** rader jämfördes och radgranskades; samtliga har tidigare rapportspår. Båda 11/26-snapshots användes (position 39 617–39 736 och 39 737–39 856). **17 måltextskillnader** fanns redan före denna batch; ingen skillnad i den engelska snapshotkällan.
- Källutfall: **58 direkta aktuella träffar**, **17 verifierade legacyalias med exakt engelsk källa**, **39 aktuella referensanvändningar** och **6 äldre nycklar utan motsvarande källa/runtime-referens**. De sex är markerade som historiska uppföljningar; de har inte behandlats som aktuellt Core-innehåll.
- **4 mål i batchen** rättades i Lokalise och API-lästes tillbaka: batterikamerans driftläge, de två Tuya-kanalnamnen och termen `delad hemlighet`. Dessutom rättades och lästes tillbaka en aktiv äldre MQTT-nyckel vars identiska engelska källtext nu finns under aktuell nyckel.
- Alla 56 referens-/aliasägarjämförelser matchar efter EZVIZ-rättelsen. 120/120 mål är ifyllda, utan pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk HA-TMX uppdaterad i `swedish-tm`-rot: **97 befintliga enheter uppdaterade, 23 tillagda**, samt 2 retroaktiva enheter rättade (aktiv legacy-MQTT-nyckel och inaktuell TOTP-referenspost). Totalt **64,524 enheter**, SHA-256 `6690e2082cecd3906d7b03c7566d4e616cd97ca154c1b80a2a39739d902421d6`. XML, ID-unikhet, samtliga 120 Lokalise-ID:n och måltexter validerade; HA/MA-TMX ligger direkt i rot.
- `TOTP` och dess svenska sammansättningar lades till i hunspell-sv efter verkliga falska positiva; **22 tester passerade**. Ingen ny release gjordes eftersom `swedish-tm`-release `v1.1.33` redan publicerades 2026-12-01.
- Ingen ny Core-källkodsbugg hittades. MQTT-referensfelet från batch 0323 är fortfarande öppet och dokumenterat.

Nästa Lokalise-position: **39 758** av **77 990**; **38 233 positioner återstår** i den aktuella indexeringen. Core-granskningen pågår och är inte färdig. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [referensägare](reference-owners-readback.json), [snapshotdiff](snapshot-diff.json), [källvägar](source-path-follow-ups.md), [källkodskontroll](source-code-findings.md), [ändrings-readback](changes-readback.json), [retroaktiva rättelser](retroactive-corrections.json) och [TMX-manifest](tmx-manifest.json).
