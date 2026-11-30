# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska`: inga anglicismer. `svlang skrivregler`: inga skrivregelfel.
- Platshållare, Markdown-länkmål, URL:er, kursivering och radbrytningar granskades på samtliga 75 poster: identiska. Inga HTML-taggar, acceleratorer eller tre likadana bokstäver i följd förekommer.
- Hunspell/Crowdin-flaggor är produktnamnen Akismet, Discourse och NetEase, Trust Level-identifierarna TL0/TL1, API- och IP-termer samt svenska sammansättningar. De kontrollerades manuellt.
- Swedish TM: befintliga svenska godkända formuleringar granskades i kontext; osäkra TM-förslag godtogs inte automatiskt. `Discourse Akismet` bevarades som produktkategori.
- 13 kvalitetsrättelser skickades som nya förslag, utan att radera eller ändra de tidigare godkända förslagen. De gäller antal inlägg, användarbiografi, loggfras, länkfraser, `feedback`, kontrollstatus och spam-status.
- Crowdin verifierade 41 nya/rättade förslag; hela komponenten är 75/75 (100% översatt). Godkännanden är oförändrade: 39/75. QA efter uppladdning: 63 passerade, 12 dokumenterade term-/produktflaggor.
