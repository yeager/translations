# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska`: inga anglicismer. `svlang skrivregler`: inga skrivregelfel.
- Hunspell/Crowdin-flaggor: `Hovringstext`, `title-attribut`, `Referreringspolicy`, `referrerpolicy`, `Ikonnamn`, `Font Awesome`, `fab-` och `custom-class`. De är granskade UI-/webbtermer, produktnamn och bokstavliga HTML/CSS-värden.
- HTML-taggar, länkexempel, attributnamn och kodliknande exempel jämfördes med källa. Inga acceleratorer eller platshållare förekommer. Inga tre identiska bokstäver i följd.
- Swedish TM: `Terms of Service` → `Användarvillkor` och `Referrer Policy` → `Referreringspolicy` valdes efter kontextgranskning. Inga maskinöversättningar godtogs automatiskt.
- Crowdin verifierade 39/39 förslag: 100% översatt, 0% godkänt. QA 27 passerade, 12 stavningsflaggor; alla gäller term-/identifierarlistan ovan.
