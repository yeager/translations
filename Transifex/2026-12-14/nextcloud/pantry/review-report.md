# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 400/400 rader i tio batcher (411 former); 102 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade terminologirader (Inventory → Lager) samt fyra pluralsträngar (åtta former) korrigerades retroaktivt; API-readback verifierad.
- Totalt granskade: 493/1 103 rader (507 former); 610 rader återstår.
- Batch 1–10 genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade, anglicismträffar var endast platshållarnamn; Hunspell-träffar är platshållare eller produktnamn. De fyra retroaktiva pluralposterna validerades också med `msgfmt`, l10n-lint och platshållarkontroll (0 fel/varningar).
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i nya batcher och retroaktiva fixar har hämtats tillbaka från API.
- Backup och TMX innehåller 493 granskade rader / 507 former. Fullständig resursgranskning pågår.
