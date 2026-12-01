# Home Assistant Core – batch 0323

Radgranskning av Lokalise-positionerna **39 278–39 397** mot Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- **120/120** rader granskade; samtliga hade tidigare rapportspår. Jämförelse med de två relevanta 2026-11-26-snapshotarna gav **1 skillnad före granskning**: position 39 393 följde Core-källans namnbyte `Advanced options` → `Additional options` och uppdaterades därför till `Ytterligare alternativ`.
- Källutfall: **92 direkta/aliasmatchningar**, **28 referensanvändningar**, 0 olösta källvägar. Alla 28 referenser matchar sina live-ägare efter synk.
- **12 Lokalise-mål** korrigerades och API-lästes tillbaka. Alla 120 mål är ifyllda, utan pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk HA-TMX uppdaterades för samtliga 120 Lokalise-ID:n. XML, unikhet, engelsk källtext och svensk måltext verifierades mot API-readback: **64,480 enheter**, SHA-256 `434977c787746c49c84b422889a6a66f8364f5373f2519fb48197e4276eaeb4d`. Alla TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv uppdaterades med `HS-färg`; 22 tester passerade. Ingen release skapades.
- En källkodsbugg noterades: klimatets MQTT-referenser för tillståndsämne och värdemall pekar på fläktinställningarnas texter. Se [källkodsfynd](source-code-findings.md); Lokalise-rader 39285–39286 följer källan tills Core-referensen rättas.

Nästa Lokalise-position: **39 398**. Core-granskningen pågår och är inte färdig. Se [alla radbeslut](rows.md), [API-readback](live-readback.json), [referensägare](reference-owners-readback.json), [käll-/historikgranskning](source-and-history-audit.json), [snapshotdiff](snapshot-diff.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [verktygsbedömning](tool-assessment.md) och [TMX-manifest](tmx-manifest.json).
