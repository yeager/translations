# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 160/160 rader i fyra batcher (167 former); 49 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade måltexter korrigerades retroaktivt för terminologisk enhetlighet (Inventory → Lager); readback verifierad.
- Totalt granskade: 253/1 103 rader (263 former); 850 rader återstår.
- Batch 1–4 genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade; batch 1–2 anglicismträffarna är platshållarnamn; batch 3 inga verktygsträffar; batch 4 Hunspell-träffar är `UPC` och variabelnamn.
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i de nya batcherna och retroaktiva fixar har hämtats tillbaka från API.
- Backup och TMX innehåller 253 granskade rader / 263 former. Fullständig resursgranskning pågår.
