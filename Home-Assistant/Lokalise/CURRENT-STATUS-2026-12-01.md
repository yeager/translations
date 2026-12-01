# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01 efter batch 0323.

## Senaste granskning

- Batch **0323**, positioner **39 278–39 397**: 120/120 rader granskade. Nästa position är **39 398**.
- 92 direkta/aliasmatchningar, 28 referensanvändningar livekontrollerade; 0 olösta källvägar. Alla referensmål matchar sina ägare.
- 12 mål ändrade/synkade i Lokalise och API-lästa tillbaka; alla 120 mål ifyllda och verifierade. 0 pluralposter, platshållarfel eller `is_unverified=true`.
- En skillnad sedan 2026-11-26: `Advanced options` blev `Additional options` i aktuell källa; svensk text synkad.
- Kanonisk TMX i `swedish-tm`-rot: 64,480 enheter; samtliga 120 Lokalise-ID:n matchar API-text; rotfiler 23, undermappar 0.
- Hunspell-sv kompletterad med `HS-färg`; 22 tester passerade. Ingen release.

## Kvarstående uppföljningar

- En bekräftad källkodsbugg i MQTT: klimatets `preset_mode_state_topic` och `preset_mode_value_template` refererar till fläktinställningarnas beskrivningar (`homeassistant/components/mqtt/strings.json`, rader 532–533 i granskad revision). Se batchrapportens `source-code-findings.md`.
- Tidigare historiska källvägsuppföljningar finns i batchrapporterna; denna batch tillför inga olösta källvägar.

**Core-granskningen är pågående, inte färdig.** Nästa arbetsmarkör är position **39 398**. Full rapport: `2026-12-01-reviewed-core-gap-0323-position-39278-39397/report.md`.
