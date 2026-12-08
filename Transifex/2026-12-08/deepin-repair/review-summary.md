# Deepin Repair – svensk radgranskning

- 143/143 aktuella strängar i två resurser manuellt granskade och översatta; det fanns ingen tidigare verifierad radgranskning att återanvända.
- Samtliga svenska mål var tomma vid den första API-avläsningen. Radvisa källor, kontexter och mål finns i `before-untranslated.json`, `review-proposal.json` och `deepin-repair-reviewed.sv.po`.
- Transifex API visar att projektet är arkiverat (`archived=true`). API-skrivning nekades med HTTP 409. Ny live-avläsning efter försöket visade att inga värden ändrats; översättningarna är därför sparade lokalt men inte publicerade.
- `msgfmt --check --check-format`: godkänd. `l10n-lint --terminology`: 143 poster, 0 fel och 0 varningar. `svlang`: naturlighet 10/10; sällsynthetsflaggor gäller egennamnet Deepin Repair och akronymerna DPKG/GRUB. Hunspell-kandidaterna DPKG, GRUB och Repair är produkt-/tekniknamn i denna kontext.
- swedish-tm kontrollerades för återkommande gränssnittstext. `Paketcache`, `Visa detaljer`, `Avbryt` och `Starta om nu` följer befintliga poster. Termbanken gav inga avvikande råd.
- 143 poster har lagts till i Transifex-TMX med status `manually-reviewed-unpublished`, så underlaget inte antyder att de har skickats eller lästs tillbaka från API:t.
