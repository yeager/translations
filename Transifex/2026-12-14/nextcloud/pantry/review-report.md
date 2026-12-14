# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 240/240 rader i sex batcher (247 former); 61 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade måltexter korrigerades retroaktivt för terminologisk enhetlighet (Inventory → Lager); readback verifierad.
- Totalt granskade: 333/1 103 rader (343 former); 770 rader återstår.
- Alla batcher genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade och anglicismträffar var oförändrade platshållarnamn; batch 5 Hunspell-träffar är produktnamn/platshållare; batch 6 endast EAN/name.
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i nya batcher och retroaktiva fixar har hämtats tillbaka från API.
- Backup och TMX innehåller 333 granskade rader / 343 former. Fullständig resursgranskning pågår.
