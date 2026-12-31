# JASP Acceptance Sampling – svensk språkgranskning

R-katalogens 252 strängar och Qt-katalogens 288 kontextbundna poster (267 unika källtexter) har översatts och granskats mot den extraherade engelska texten. De svenska texterna omfattar även beskrivningar av bayesiansk provtagning och samplingsdiagnostik.

## Kontroller
- Officiell R-extraktion jämfördes med en separat kontroll av R-kodens litteraler.
- Qt-katalogen extraherades med lupdate.
- msgfmt godkände katalogerna. R gjorde 252 korrekta gettext-uppslag och 48 formateringstester med sprintf.
- Qt kompilerade 288 översättningar med lrelease. Samtliga 288 uppslag gav förväntad text.
- l10n-lint rapporterade 0 fel och 8 varningar. Varningarna gäller huvudsakligen interpunktion och textformatering.
- svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Facktermer, kod, HTML och platshållare ger många stavningsförslag. TM-träffar är förslag och skrivs inte in automatiskt.
- Gitleaks fann inga hemligheter.

## Återskapa
Kör build-r.py, build-qt.py och combine.py i den ordningen. Testerna förutsätter lokal R, Qt, gettext och de granskningsverktyg som anges i skripten.

## Publicering
Detta är en lokal språkgranskning. Katalogerna har inte laddats upp till Weblate eller lagts in i JASP:s källkod. Fullständig körning i JASP har inte verifierats. JASP:s genererade kataloger ska hanteras genom projektets översättningsflöde.
