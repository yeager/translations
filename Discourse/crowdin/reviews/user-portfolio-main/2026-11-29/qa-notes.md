# User Portfolio – granskning 2026-11-29

- Alla 9 aktuella källfraser radgranskades och nyöversattes.
- `msgfmt --check --check-format`: godkänd. `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv --reference source.pot`: inga fel eller varningar.
- `svlang skrivregler` och `svlang svengelska`: inga fynd. Hunspell-sv flaggar endast det tekniska namnet `discourse-topic-thumbnails`.
- Crowdin preflight: endast stavningsflagga för det bevarade komponentnamnet. Post-upload QA: 8/9 godkända; samma enda QA-flagga gäller identifieraren.
- Samtliga 9 texter återlästes exakt. Översättningsgrad 100 %, godkännandegrad 0 % oförändrad.
- `0` i kategorivärdet bevaras, ikonnamnet lokaliseras inte, frågetecknet i inställningsfrågan finns kvar och den avslutande frasen för tomtillståndet är fortfarande öppen så att kategorilänken kan följa naturligt.
