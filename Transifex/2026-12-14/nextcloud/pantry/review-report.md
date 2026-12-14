# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 120/120 rader i tre batcher; 36 rättelser sparade och API-readback-verifierade.
- Totalt granskade: 213/1 103 rader (220 former); 890 rader återstår.
- Batch 1: msgfmt 40 översatta meddelanden; l10n-lint 0 fel/varningar (1 informativ platshållarflytt); svlang inga skrivregelfel och anglicismträffarna är platshållarnamn; Hunspell-träffar är platshållarnamn. Batch 2: l10n-lint 0 fel/varningar; svlang/Hunspell-träffar är platshållarnamn. Batch 3: msgfmt 40 översatta meddelanden, l10n-lint 0 fel/varningar, svlang inga anglicismer/skrivregelfel, Hunspell 0 okända ord.
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i de nya batcherna har hämtats tillbaka från API.
- Backup och TMX innehåller 213 granskade rader / 220 former. Fullständig resursgranskning pågår.
