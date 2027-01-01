# JASP BSTS – svensk språkgranskning

Lokalt förslag för [PR 180](https://github.com/jasp-stats/jaspBsts/pull/180), revision 0023c0db18c2d89b3422f7433c48bef6312a0945.

37 R-poster och 54 Qt-poster har översatts. Den nya platshållaren ”Yearly” återges som ”Årligen”. Granskningen omfattar även tillståndsmodeller, MCMC, koefficienter och prognoser.

Kör build-r.py, build-qt.py och combine.py för att återskapa katalogerna från reviewed-r.tsv och reviewed-qml.tsv. Den separata R-extraktionen matchade alla 37 mallnycklar.

## Kontroller
- Msgfmt, 37 R-uppslag, 6 sprintf-fall och 54 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 3 interpunktionsvarningar för meddelandet med kodidentifierare.
- Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm användes som stöd. Gitleaks fann inga träffar.
- Fullständig JASP-körning har inte verifierats. Ingen Weblate-uppladdning eller ändring av projektets genererade kataloger gjordes.
