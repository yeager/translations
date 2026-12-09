# SuperTux – svensk språkgranskning

- Granskade hela katalogen: 2418 strängar i 25 resurser; individuella beslut finns för samtliga, inga väntande.
- Ändrade 147 svenska översättningar efter radgranskning. Hela PO/TMX, ändringslista och granskning per sträng finns i arkivet.
- Skickade upp 51 ändrade strängar via Transifex API. 2367 granskade strängar var redan identiska med den liveversion som hämtades före uppladdningen.
- Hämtade sedan alla 2418 källsträngar och 2418 svenska översättningar på nytt; samtliga 2418 måltexter matchar det granskade resultatet (0 avvikelser).
- `msgfmt --check --statistics`: 2 418 översatta meddelanden. `l10n-lint`: 0 fel och 21 varningar. Varningarna gäller främst källans/skiftets skiljetecken och nummer eller nivåbeteckningar som `3-1`, `248-236` och `1-1`; de är granskade i sitt sammanhang. En varning gäller engelska ord i ett äldre berättelsemeddelande och en enstaka mellanslag före kolon i en brevtext.
- `svlang`: inga anglicismer eller skrivregelfel. Hunspell-listan över okända ord har sparats; den innehåller bland annat spelnamn, filnamn, kodtermer och namn som Tux, Nolok och Granito, vilka har granskats som egennamn/tekniska termer.
- Transifex-kontot tillåter översättningsändringar men inte att sätta reviewer/proofreader-status via API.
