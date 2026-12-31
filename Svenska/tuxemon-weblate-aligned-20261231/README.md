# Tuxemon – svensk fil anpassad till Weblate

Den aktuella engelska Weblate-exporten innehåller 2 052 nycklar. Den skiljer sig från utvecklingsgrenens katalog. `sv.po` innehåller 2 051 svenska värden för Weblates nycklar. En post, `omnichannelarrives2`, saknar källtext och har lämnats tom.

Tio beskrivningar saknar engelsk text på Weblate. Deras svenska förslag kommer från utvecklingsgrenens motsvarande nycklar och behöver bekräftas av projektet. De listas i `development-source-only.json`. Övriga värden har överförts genom jämförelse av engelsk källtext eller översatts särskilt för Weblate-exporten.

Weblate svarade HTTP 403 när svenska skulle skapas. Ingen fil laddades upp. Filen är ett lokalt förslag tills projektets behörigheter medger skapande.

Tuxemons egen kompilator och översättare verifierade samtliga 2 051 värden. Platshållarna matchar källtexten. L10n-lint på engelska och svenska textpar gav noll fel och 20 varningar. Kontroll direkt på de symboliska PO-nycklarna ger andra resultat. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

GNU msgfmt rapporterar sju fel om avslutande radbrytningar. Den normaliserade engelska Weblate-exporten ger också sju sådana fel. Radbrytningar i den svenska texten har bevarats där det är möjligt. Full spelkörning har inte verifierats.

`align.py` bygger filen från den sparade Weblate-exporten, lokala utvecklingskataloger och `manual.json`. `verify.py` tar sökvägen till projektets utvecklingskopia som argument.
