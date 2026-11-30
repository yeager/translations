# DiscoTOC – granskning 2026-11-29

- Alla 11 aktuella Crowdin-strängar granskades rad för rad och översattes.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` (svenska och terminologi): inga fel eller varningar. `svlang skrivregler` och `svlang svengelska`: inga fynd. Hunspell-sv: inga stavningsflaggor.
- Crowdin QA: 11/11 passerade både före och efter uppladdning. Alla 11 förslag återlästes exakt; översättningsgrad 100 %, godkännandegrad 0 % oförändrad.
- Den befintliga nyckeln `table_of_contents` verkar inte längre användas i komponentkoden, men finns kvar i Crowdin och fick en granskad svensk översättning. `<b>`-taggarna i svaret om TOC-inställningen bevarades exakt.
