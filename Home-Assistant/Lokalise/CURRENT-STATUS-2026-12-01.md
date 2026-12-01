# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0324.

## Senaste granskning

- Batch **0324**, positioner **39 398–39 517**: 120/120 rader granskade. Nästa position är **39 518**.
- 43 direkta träffar, 13 verifierade källalias och 77 referensanvändningar mot 56 unika ägare; 0 olösta källvägar. Referensmålen matchar sina live-ägare.
- 9 mål ändrade i Lokalise och API-lästa tillbaka; alla 120 mål är ifyllda och verifierade. 0 pluralposter, platshållarfel eller `is_unverified=true`.
- Kanonisk TMX i `swedish-tm`-rot: 64,484 enheter; samtliga 120 Lokalise-ID:n verifierade; 116 uppdaterade, 4 tillagda; 23 rotfiler och 0 i undermappar.
- Hunspell-sv kompletterad med `Nearcast` och `stegstorleken`; 22 tester passerade. Ingen release.

## Kvarstående uppföljningar

- Bekräftat MQTT-källreferensfel för klimatets preset state-topic och value-template kvarstår från batch 0323; se rapportens `source-code-findings.md` där.
- Äldre historiska källvägsuppföljningar från tidigare batcher finns kvar i sina rapporter.

**Core-granskningen är pågående, inte färdig.** Nästa arbetsmarkör är position **39 518**. Full rapport: `2026-12-01-reviewed-core-gap-0324-position-39398-39517/report.md`.
