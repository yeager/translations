# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 40/40 rader (42 former); 11 rättelser sparade och API-readback-verifierade.
- Totalt granskade: 133/1 103 rader (138 former); 970 rader återstår.
- Alla platshållare bevarade. `msgfmt`: 40 översatta meddelanden. `l10n-lint`: 0 fel, 0 varningar, 1 informationsnotis om naturlig platshållarflytt. `svlang`: inga anglicismer eller skrivregelfel; sällsynta ordträffar är platshållare. Hunspell-träffarna är samma platshållarord.
- Terminologikontroll: befintliga svenska verbformer för `Select`/`selected` stödjer `Markera`; inga Pantry-specifika termer fanns i termbanken.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i batchen har hämtats tillbaka från API.
- Backup och TMX innehåller 133 granskade rader / 138 former. Fullständig resursgranskning pågår.
