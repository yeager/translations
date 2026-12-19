# hunspell-sv und Crowdin QA-undantag — QOwnNotes fuzzy-granskning

- `-ize` och `-ise` i ordboksvarianter — tekniska stavningsmönster som är synliga namn på Sonnet-varianter; suffixen bevaras avsiktligt.
- `ё` — den kyrilliska bokstaven som källkoden benämner “yo”; teknisk stavningsvariant, inte svensk löptext.
- `CSV-filen` — korrekt svensk böjning av filformatets namn; Crowdin stavningsvarning är falskt positiv.
- `%v av %m bokmärken har importerats` — korrekt svensk plural i stället för engelsk `(s)`-notation; Crowdin parentesvarning är falskt positiv.

Kolonböjningsregeln i `QA-POLICY.md` gäller snävt för svenska former som `URL:en` och `API:ns`; ingen sådan varning uppstod i denna batch. Övriga QA-flaggor granskades individuellt.
