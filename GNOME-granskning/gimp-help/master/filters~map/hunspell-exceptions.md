# Hunspell-SV: dokumenterade undantag

Katalogen kontrollerades med `hunspell -d sv_SE` efter att DocBook-taggar och URL:er tagits bort. Hunspell rapporterade 38 unika token. De granskades i sitt sammanhang; ingen ytterligare ändring behövdes.

- **GIMP-etiketter och tangentnamn:** `Aux`, `Bumpmap`, `Shift`, `Plattlägg`. `Bumpmap` och `Plattlägg` återger befintliga GIMP-etiketter; `Aux` förekommer som bokstavlig gränssnittsetikett.
- **Tekniska termer och etablerade sammansättningar:** `Droste-effekt`, `Gitterstorlek`, `grånivåer`, `ihopdragning`, `Omsamplingsmetod`, `Reflektivitet`, `rityta`, `Samplare`, `Stegstorlek`, `Substeg`, `toningskarta`, `toningskurva`, `Toningsskala`, `Uttoningsfärg`.
- **Namn, symboler och koordinater:** `Mandelbrot`, `Waldherr`, `JX`, `JY`, `X1`, `X2`, `Y1`, `Y2`, `CC`.
- **Kod och matematiska värden som måste stå kvar:** `frac`, `intensity`, `-15`, `-32`, `-4`.
- **Källmaterial som inte är svensk löptext:** `TODO` finns redan i den engelska dokumentationskällan och är lämnat som källfel; den svenska PO-filen introducerar det inte.

Upprepade former med punkt (`ritytan.`, `toningskarta.`, `toningskurvan.`) är samma dokumenterade ord i meningsslut. XML-taggar och attribut togs bort före stavningskontrollen och räknas inte som svenska ord.
