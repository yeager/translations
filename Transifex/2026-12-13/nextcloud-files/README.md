# Nextcloud Files: svensk granskning (2026-12-13)

Den aktuella resursen har 436 översatta strängar och inga tomma. Jämförelse mot granskad svensk TM gav 80 exakta träffar. De återstående 356 strängarna radgranskas manuellt. Fyra block (160 rader) är klara; 196 rader återstår.

Hittills har 31 översättningar korrigerats och lästs tillbaka från Transifex API. Befintliga formuleringar som bedömts korrekta har behållits. Ändringar gjordes bland annat i aktivitetsmeddelanden, ägaröverföring, filnamnsrensning, kvotmeddelanden och inställningar för fillistan.

Batchunderlagen innehåller API-snapshot före/efter, TM-matchning, radvisa beslut, PO-filer och verktygsresultat. `svlang` skrivregler, svengelska och konsekvenskontroll kördes för varje batch, liksom `l10n-lint`, `msgfmt --check` och Hunspell. Inga fel eller varningar i `l10n-lint` hittades i de fyra första blocken.
