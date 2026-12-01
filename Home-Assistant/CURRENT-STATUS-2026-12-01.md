# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0326.

## Senaste granskning

- Batch **0326**, positioner **39 638–39 757**: 120/120 rader granskade och jämförda med två 11/26-snapshots. Alla hade tidigare rapportspår; 17 äldre målskillnader kontrollerades mot aktuell källa/ägare och historik.
- Källutfall: 58 direkta träffar, 17 exakt matchade legacyalias, 39 referensanvändningar och 6 historiska källvägar utan aktuell Core-källa/runtime-referens. 56 ägarjämförelser, alla matchar.
- **4 Lokalise-mål** ändrade i batchen och API-lästa tillbaka; dessutom 1 äldre aktiv MQTT-aliasrättning. 120/120 mål ifyllda; inga pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk HA-TMX direkt i `swedish-tm`-rot: 64,524 enheter; 97 befintliga batchenheter uppdaterade, 23 tillagda och 2 retroaktiva TMX-poster rättade. SHA-256 `6690e2082cecd3906d7b03c7566d4e616cd97ca154c1b80a2a39739d902421d6`; 0 HA/MA-TMX i undermappar.
- Hunspell-sv fick TOTP-akronymen och svenska sammansättningar; 22 tester passerade. Ingen ny release eftersom `swedish-tm` `v1.1.33` redan publicerades 2026-12-01.

## Kvarstående uppföljningar

- Sex äldre Lokalise-nycklar saknar aktuell Core-källa/runtime-referens; se batch 0326 `source-path-follow-ups.md`.
- MQTT-källreferensbuggen i klimatets preset state-topic/value-template kvarstår från batch 0323; se `source-code-findings.md` där.

**Core-granskningen pågår, inte är färdig.** Nästa position: **39 758** av 77 990; **38 233 återstår**. Full rapport: `Lokalise/2026-12-01-reviewed-core-gap-0326-position-39638-39757/report.md`.
