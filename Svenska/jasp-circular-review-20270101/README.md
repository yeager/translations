# JASP Circular – svensk språkgranskning

Lokalt förslag för [PR 118](https://github.com/jasp-stats/jaspCircular/pull/118), revision 1e9259c6e6a461b019ca4fa02514de1483ce82bf.

59 R-poster och 47 Qt-kontextposter (45 unika texter) har översatts. Granskningen omfattar cirkulär statistik, fördelningar, ANOVA, antagandekontroller och testvarningar.

R-mallen i pr-extract har uppdaterats med den faktiska källtexten för Raos test. Projektets pot-fil innehöll en äldre formulering med en annan platshållare. Den separata R-extraktionen sparas i R-source.pot.

Kör build-r.py, build-qt.py och combine.py för att återskapa katalogerna från reviewed-r.tsv och reviewed-qml.tsv.

## Kontroller
- Msgfmt, 59 R-uppslag, 17 sprintf-fall och 47 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 1 varning för versionsnumret 0.4-93 i en referens.
- Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm användes som stöd. Namn och facktermer ger stavningsförslag. Gitleaks fann inga träffar.
- Fullständig JASP-körning har inte verifierats. Ingen Weblate-uppladdning eller ändring av projektets genererade kataloger gjordes.
