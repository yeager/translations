# Home Assistant Core – batch 0324

Radgranskning av Lokalise-positionerna **39 398–39 517** mot Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- **120/120** rader granskade; samtliga hade tidigare rapportspår. Jämförelse med två relevanta 2026-11-26-snapshotar visade **8 värdeskillnader före denna granskning**; dessa spårades till tidigare granskning eller namnbytet `Advanced options` → `Additional options`, inte till oupptäckta nycklar.
- Källutfall: **43 direkta matchningar**, **13 aliasmappningar** och **77 referensanvändningar** mot **56 unika live-ägare**; 0 olösta källvägar. Samtliga referensmål matchar efter synk.
- **9 Lokalise-mål** korrigerades och API-lästes tillbaka. Alla 120 mål är ifyllda, utan pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk HA-TMX uppdaterad för samtliga 120 Lokalise-ID:n: 116 enheter uppdaterade, 4 tillagda; XML, ID-unikhet samt svenska mål och engelska källor validerade. **64,484 enheter**, SHA-256 `3a3c0f57fbe80dd51501e5ac2d4826f0e562992308626f96646f361a94599db6`. Alla HA/MA-TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv kompletterad med `Nearcast` och `stegstorleken`; **22 tester passerade**. Ingen release skapades.
- Ingen ny källkodsbugg upptäcktes. MQTT-referensfelet från batch 0323 kvarstår som öppen Core-uppföljning.

Nästa Lokalise-position: **39 518**. Core-granskningen pågår och är inte färdig. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [referensägare](reference-owners-readback.json), [käll-/historikgranskning](source-and-history-audit.json), [snapshotdiff](snapshot-diff.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [verktygsbedömning](tool-assessment.md) och [TMX-manifest](tmx-manifest.json).
