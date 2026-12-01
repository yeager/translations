# Home Assistant Core – batch 0325

Radgranskning av Lokalise-positionerna **39 518–39 637** mot Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- **120/120** rader granskade; alla hade tidigare rapportspår. Snapshotjämförelsen från 2026-11-26 innehöll **1 värdeskillnad före granskning**: position 39 525 uppdaterades från `Avancerade alternativ` enligt äldre källa till `Ytterligare alternativ` enligt nuvarande `Additional options`; övriga mål kontrollerades mot aktuell Core-källa och/eller live-ägare.
- Källutfall: **62 direkta träffar**, **23 legacyvägar till aktuell referens** och **1 mappad källtextuppdatering** (`temperature` → `temperature_kelvin`, med kelvin tillagt); **57 referensanvändningar** mot **37 unika ägare**. 0 olösta källvägar.
- **2 Lokalise-mål** korrigerades och API-lästes tillbaka. Alla 120 mål är ifyllda, utan pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk HA-TMX uppdaterad för samtliga 120 Lokalise-ID:n: 103 enheter uppdaterade och 17 tillagda. Rapportlänkarna för föregående batch rättades retroaktivt. XML, ID-unikhet, engelska källor och svenska mål validerade. **64,501 enheter**, SHA-256 `7ae6a88c153ca86ffd4366b416eaba48e6a9a948facbbaba235d99fbba19ca15`. Alla HA/MA-TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv kompletterad med `tupel`, `talformatet` och `HS-färgkommando`; **22 tester passerade**. Ingen release skapades.
- Ingen ny källkodsbugg upptäcktes. MQTT-referensfelet från batch 0323 kvarstår som öppen Core-uppföljning.

Nästa Lokalise-position: **39 638**. Core-granskningen pågår och är inte färdig. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [referensägare](reference-owners-readback.json), [käll-/historikgranskning](source-and-history-audit.json), [snapshotdiff](snapshot-diff.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [verktygsbedömning](tool-assessment.md) och [TMX-manifest](tmx-manifest.json).
