# Placeholder Theme Component – granskning 2026-11-29

- 10/10 Crowdin-strängar radgranskades och nyöversattes. De två identiska `Add Placeholder`-raderna granskades separat och fick samma svenska text. Gransknings-PO:t har 9 unika källrader.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` ger inga fel eller varningar. `svlang skrivregler` och `svlang svengelska`: inga fynd. Hunspell-sv: inga stavningsflaggor.
- Crowdin QA 8/10 passerar. De två markeringarna gäller källans `(s)`-notation i `Default value(s)`/`Optional value(s)`. Svenskan använder naturliga pluralformer (`Standardvärden`, `Valfria värden`) enligt källkontexten, i stället för den engelska parentesnotationen.
- Alla 10 översättningar återlästes exakt via API; 100 % översatt, 0 % godkänt. Godkännandelistan är oförändrad.
- I syntaxexemplet översattes användarens nyckelnamn `Key` till `Nyckel`, medan de två `=`-avgränsarna bevarades exakt. Ingen HTML eller accelerator förekommer i strängarna.
