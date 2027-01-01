# JASP esci – svensk språkgranskning

Lokalt förslag för [PR 19](https://github.com/jasp-stats/jaspEsci/pull/19). R- och Qt-katalogerna bygger på PR-grenens källor.

84 R-poster och 549 Qt-kontextposter (269 unika texter) har översatts. Den separata R-extraktionen visade att mallen ännu använde ”Cases” där PR:n använder ”Cases with the outcome”. Den lokala mallen och översättningen har anpassats till den nya nyckeln.

Kör build-r.py, build-qt.py och combine.py för att återskapa katalogerna från reviewed-r.tsv och reviewed-qml.tsv.

## Kontroller
- Msgfmt, 84 R-uppslag och 549 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 0 varningar för 633 kontextposter.
- Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm användes som stöd. Gitleaks fann inga träffar.
- Fullständig körning i JASP har inte verifierats. Ingen Weblate-uppladdning eller ändring av projektets genererade kataloger gjordes.
