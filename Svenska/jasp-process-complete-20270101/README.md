# JASP Process – svensk språkgranskning

Katalogerna bygger på [PR 255](https://github.com/jasp-stats/jaspProcess/pull/255), revision ccccf3b228ae6789fd40b69da66edb769677c7bc. Huvudgrenens jämförelserevision är 081b9eb508525f3c7889a03323bd9518cdd62e7b.

95 R-poster och 193 kontextbundna Qt-poster (144 unika texter) har översatts och granskats. Arbetet omfattar modelltermer, diagnostik, mediering och valideringsmeddelanden.

## Kontroller
- Msgfmt godkände katalogerna. R gav 95 korrekta gettext-uppslag och 14 sprintf-fall. Qt kompilerade och gav 193 korrekta uppslag.
- L10n-lint rapporterade 0 fel och 1 varning. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Kod, förkortningar och facktermer ger stavningsförslag.
- Gitleaks fann inga hemligheter.

## Återskapa och status
Kör build-r.py, build-qt.py och combine.py. Källsnapshots finns i pr-extract. Detta är en lokal kataloggranskning. Ingen uppladdning eller källkodsändring har gjorts. Fullständig körning i JASP har inte verifierats.
