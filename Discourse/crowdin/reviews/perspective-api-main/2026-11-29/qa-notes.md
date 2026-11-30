# QA-anteckningar: Perspective API

- Samtliga 16 strängar är synliga, unika källrader (inga dolda eller duplicerade Crowdin-rader).
- `msgfmt --check --check-format` och `l10n-lint --language sv --terminology --reference source.pot` passerar. Formatkontrollen bekräftar platshållare, kod, URL:er, terminal interpunktion och regeln mot tre identiska bokstäver i följd.
- Hunspell flaggar bara produktnamnen `Discourse` och `Perspective`, API-termen `API-nyckel` samt kodidentifieraren `perspective_backfill_posts`. Dessa är motiverade undantag; `insticksmodul` och vanliga böjningar godtas.
- Crowdin QA flaggar fem produkt-/terminologiförekomster: Discourse/Perspective, API-nyckel och Perspective API. Ingen är en svensk stavmiss.
- `svlang` hittar ovanliga produktnamn och V2-flaggor i korrekta svenska imperativ och rubrikformuleringar. Dessa är verktygsfalsklarm; varje rad har granskats manuellt.
- Ingen accelerator, HTML eller Markdown förekommer förutom den oförändrade inline-kodnyckeln på sträng 58787.
- Källan för sträng 122930 anger att båda orden är produktnamn. Därför föreslås samma text oförändrad för att Crowdin ska kunna markera raden översatt.
