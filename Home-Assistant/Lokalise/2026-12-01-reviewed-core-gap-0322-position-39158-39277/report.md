# Home Assistant Core – batch 0322

Radgranskning av Lokalise-positionerna **39 158–39 277**. Aktuell Core-revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- **120/120** rader granskades mot aktuell källtext, föregående rapporter, TMX och live-Lokalise. Alla 120 hade tidigare rapportspår; jämförelsen med de två relevanta 2026-11-26-snapshotarna visade **0 skillnader** före granskningen.
- Källutfall: **80 direkta källmatchningar**, **12 referensanvändningar** med aktiva ägare och **28 äldre Alexa-nycklar** med exakt historisk källmatchning. **0 olösta källvägar**.
- **12 Lokalise-mål** korrigerades och API-lästes tillbaka. Det omfattar idiomatiska PlayStation-felmeddelanden, konsekventa MQTT-termer för driftläge/på-av samt två referensmål som nu exakt följer HA:s ägaröversättningar. Alla poster är `is_unverified=false`.
- Efter synkningen matchar **12/12 referenser** sina svenska ägare. Platshållare, länkar och inline-kod bevarades; 0 tomma mål, pluralposter, strukturavvikelser eller övriga ogranskade flaggor.
- Kanonisk HA-TMX uppdaterades för samtliga 120 ID:n och validerar med **64,480 enheter**. Alla TMX-filer ligger direkt i `swedish-tm`-rot.
- Hunspell-sv fick två granskade ordlisteposter; **22 tester passerade**. Ingen release skapades.
- Ingen bekräftad Core-källkodsbugg hittades i spannet; bedömningen av den delade MQTT-etikettreferensen finns i [källkodsfynd](source-code-findings.md).

Nästa Lokalise-position: **39 278**. Core-granskningen fortsätter och är inte klar. Se [alla radbeslut](rows.md), [live-readback](live-readback.json), [referensägare](reference-owners-readback.json), [källhistorik](historical-source-readback.json), [snapshotdiff](snapshot-diff.json), [ändrings-readback](changes-readback.json), [källvägar](source-path-follow-ups.md), [verktygsbedömning](tool-assessment.md) och [TMX-manifest](tmx-manifest.json).
