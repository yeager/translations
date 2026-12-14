# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 320/320 rader i åtta batcher (329 former); 87 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade måltexter korrigerades retroaktivt för terminologisk enhetlighet (Inventory → Lager); readback verifierad. Fyra flertalssträngar (åtta former) korrigerades retroaktivt så att singular och plural följer samma granskade översättning; API-readback verifierad.
- Totalt granskade: 413/1 103 rader (425 former); 690 rader återstår.
- Alla batcher genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade, anglicismträffar var endast platshållarnamn; Hunspell-träffar är platshållare eller produktnamn. De fyra retroaktiva pluralposterna validerades också med `msgfmt`, l10n-lint och platshållarkontroll (0 fel/varningar).
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i nya batcher och retroaktiva fixar har hämtats tillbaka från API.
- Backup och TMX innehåller 413 granskade rader / 425 former. Fullständig resursgranskning pågår.
