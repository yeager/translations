# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska`: inga anglicismer. `svlang skrivregler`: inga skrivregelfel.
- Platshållarna `%{question}`, `%{min}`, `%{max}` och `%{count}` bevarades exakt. Inga HTML-taggar, URL:er eller acceleratorer förekommer. Inga tre identiska bokstäver i följd.
- Swedish TM: `Username` → `Användarnamn`, `Email` → `E-post` och `Export CSV` → `Exportera CSV` kontrollerades mot exakta träffar.
- Strängen `survey` är en maskinidentifierare utan visningsanrop och lämnades oförändrad. Crowdin QA:s enda stavningsflagga gäller den här identifieraren.
- Crowdin verifierade alla 34 förslag: 100% översatt, 0% godkänt; QA 33 passerade och 1 dokumenterad identifierarflagga.
