# F-Droid – kontroll av webbplatskatalogerna

Kontrollen omfattade 2 039 dokumentationsposter, 349 sidposter och 4 890 nyhetsposter före de två senare språkändringarna. Liquid-uttryck och webbadresser stämde mellan engelska och svenska. Sjutton skillnader i kodmarkering granskades. De flesta är tillagda markeringar kring kommandon och filnamn. Två gäller översatta gränssnittsetiketter och en en matematisk beskrivning.

Hela underlaget kördes genom msgfmt, l10n-lint, svlang, Hunspell, Swedish FOSS Terminology och svenska översättningsminnen. L10n-lint gav 0 fel och 1 038 varningar, främst om interpunktion och gränstecken. De 57 numeriska träffarna granskades för bland annat utskrivna tal, decimaltecken och versionsnummer. Svlang och stavningskontrollen ger även träffar på kod och namn. Alla automatiska träffar har inte bedömts semantiskt.

Rapporterna finns komprimerade med gzip. audit.py jämför uttryck, adresser och kodmarkeringar i käll- och måltext. Katalogerna finns i fdroid-site-current-source-20270101 och fdroid-website-readiness-20261231. Efterföljande ändringar i nyheterna finns i fdroid-site-posts-followup-20270101.
