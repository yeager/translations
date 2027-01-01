# JASP JAGS – svensk språkgranskning

Lokalt förslag för [PR 234](https://github.com/jasp-stats/jaspJags/pull/234), revision 20eaaea334ebee92d40714db46c5cf7f9d499e6e.

62 R-poster och 152 Qt-poster har översatts. En R-nyckel som saknades i projektets pot-mall hämtades från en separat extraktion av R-koden. Qt-källtexterna överensstämmer med projektets 152 malltexter.

Granskningen omfattar MCMC, posteriorfördelningar, diagnostik, diagram, parameterurval och export. Översättningarna finns i reviewed-r.tsv och reviewed-qml.tsv. Kör build-r.py, build-qt.py och combine.py för att återskapa katalogerna från de sparade mallarna.

## Kontroller
- Msgfmt godkände båda katalogerna. R gav 62 korrekta gettext-uppslag och 17 sprintf-fall. Qt gav 152 korrekta uppslag.
- L10n-lint gav 0 fel och 3 interpunktionsvarningar. Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm kördes som stöd. Facktermer och kod ger många stavningsförslag. Gitleaks fann inga träffar.
- Fullständig körning i JASP har inte verifierats. Ingen uppladdning eller ändring av projektets genererade kataloger har gjorts. Förslaget är lokalt enligt projektets arbetsflöde för genererade översättningar.
