# Nextcloud Pantry – granskningsstatus

- Färsk API-inventering: 1 103 strängar, samtliga har svensk måltext.
- Tidigare granskning från 2026-12-12 återanvänd och liveavstämd: 93/93 rader (96 former); källor och mål är oförändrade sedan readback.
- Ny radgranskning 2026-12-14: 520/520 rader i tretton batcher (540 former); 132 rättelser sparade och API-readback-verifierade.
- Två tidigare granskade terminologirader (Inventory → Lager) samt fyra pluralsträngar (åtta former) korrigerades retroaktivt; API-readback verifierad.
- Totalt granskade: 613/1 103 rader (636 former); 490 rader återstår.
- Batch 1–13 genomgick l10n-lint (0 fel/varningar per batch), svlang, Hunspell och platshållarkontroll. svlang skrivregler passerade, anglicismträffar var endast platshållarnamn; Hunspell-träffar är platshållare eller produktnamn. De fyra retroaktiva pluralposterna validerades också med `msgfmt`, l10n-lint och platshållarkontroll (0 fel/varningar).
- Terminologikontroll: termbanken stödjer `Markera` för Select/selected; inga Pantry-specifika poster hittades.
- Transifex granskningsflagga kan inte sättas med kontots behörighet; varje måltext i nya batcher och retroaktiva fixar har hämtats tillbaka från API.
- Backup och TMX innehåller 613 granskade rader / 636 former. Fullständig resursgranskning pågår.

- Batch 11: 40 rader, 42 former, 16 rättelser; samtliga poster API-readback-verifierade. Verktyg: `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade. Hunspell-träffar är platshållarnamn (`amount`, `level`, `onHand`, `target`).

- Batch 12: 40 rader, 44 former, 4 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade. Hunspell-träffar är platshållarnamn (`amount`, `target`, `value`).

- Batch 13: 40 rader, 43 former, 10 rättelser; samtliga poster API-readback-verifierade. `msgfmt`, `l10n-lint`, svlang anglicismer och skrivregler passerade.
