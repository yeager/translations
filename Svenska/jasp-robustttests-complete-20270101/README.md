# JASP Robust T-Tests – svensk språkgranskning

Katalogerna bygger på [PR 95](https://github.com/jasp-stats/jaspRobustTTests/pull/95), revision 0d6bbfffa5bb5fc81e7365993ee6ea54c0737471. Huvudgrenens jämförelserevision är 98ab6ed2f416770f9e37922adf78b7c1b2fbce63.

66 R-poster och 90 kontextbundna Qt-poster (80 unika texter) har översatts och granskats. Granskningen omfattar bland annat priorfördelningar, precisionsfördelning och frihetsgrader för extremvärden.

## Kontroller
- Msgfmt godkände katalogerna. R gav 66 korrekta gettext-uppslag och 13 sprintf-fall. Qt kompilerade och gav 90 korrekta uppslag.
- L10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd.
- Gitleaks fann inga hemligheter.

## Återskapa och status
Kör build-r.py, build-qt.py och combine.py. Källsnapshots finns i pr-extract. Detta är lokal kataloggranskning. Ingen uppladdning eller källkodsändring har gjorts. Fullständig körning i JASP har inte verifierats.
