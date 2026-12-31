# JASP BFpack – svensk språkgranskning

Katalogerna bygger på [PR 52](https://github.com/jasp-stats/jaspBfpack/pull/52), revision 41e3a9922a3afe5b39b62c1d32d4eed2f0b75779. Huvudgrenens jämförelserevision är a4d0437682dd81982e6ca4b4f0c4bafcfaf32773.

81 R-poster och 188 kontextbundna Qt-poster (163 unika texter) har översatts och granskats. PR:n ändrar visningen av testvärdesetiketten utan att ändra parameternamn eller matematiska operatorer.

## Kontroller
- Msgfmt godkände katalogerna. R gav 81 korrekta gettext-uppslag och 11 sprintf-fall. Qt kompilerade och gav 188 korrekta uppslag.
- L10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd.
- Gitleaks fann inga hemligheter.

## Återskapa och status
Kör build-r.py, build-qt.py och combine.py. Källsnapshots finns i pr-extract. Detta är lokal kataloggranskning. Ingen uppladdning eller källkodsändring har gjorts. Fullständig körning i JASP har inte verifierats.
