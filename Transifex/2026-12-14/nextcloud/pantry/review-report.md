# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 80/80 rader i två batcher (84 former); 21 rättelser sparade och API-readback-verifierade.
- Totalt granskade: 173/1 103 rader (180 former); 930 rader återstår.
- Alla platshållare bevarade. Batch 1: `msgfmt` 40 översatta meddelanden; l10n-lint 0 fel och varningar, 1 informationsnotis om naturlig platshållarflytt. Batch 2: l10n-lint 0 fel/varningar. svlang skrivregler passerade; anglicismträffarna är enbart oförändrade platshållarnamn. Hunspell-träffarna är enbart platshållarnamn.
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i båda nya batcherna har hämtats tillbaka från API.
- Backup och TMX innehåller 173 granskade rader / 180 former. Fullständig resursgranskning pågår.
