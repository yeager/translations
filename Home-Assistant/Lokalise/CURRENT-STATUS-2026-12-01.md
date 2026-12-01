# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0325.

## Senaste granskning

- Batch **0325**, positioner **39 518–39 637**: 120/120 rader granskade. Nästa position är **39 638**.
- 62 direkta träffar, 23 verifierade alias till aktuella referenser och 1 mappad källtextuppdatering (`temperature` → `temperature_kelvin`); 57 referensanvändningar mot 37 ägare; 0 olösta källvägar.
- 2 mål ändrade i Lokalise och API-lästa tillbaka; alla 120 ifyllda och verifierade. 0 pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk TMX i `swedish-tm`-rot: 64,501 enheter; samtliga 120 Lokalise-ID:n verifierade; 103 uppdaterade, 17 tillagda; 23 rotfiler och 0 i undermappar.
- Hunspell-sv kompletterad med `tupel`, `talformatet` och `HS-färgkommando`; 22 tester passerade. Ingen release.

## Kvarstående uppföljningar

- Bekräftat MQTT-källreferensfel för klimatets preset state-topic och value-template kvarstår från batch 0323; se batchrapportens `source-code-findings.md`.
- Äldre historiska källvägsuppföljningar från tidigare batcher finns kvar i sina rapporter.

**Core-granskningen är pågående, inte färdig.** Nästa arbetsmarkör är position **39 638**. Full rapport: `2026-12-01-reviewed-core-gap-0325-position-39518-39637/report.md`.
