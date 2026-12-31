# JASP Prophet – svensk översättningsgranskning

Lokalt underlag för [PR 168](https://github.com/jasp-stats/jaspProphet/pull/168), revision 1dee4b91e8e0510c6916e45ef6b784ad8fe58d73.

R-sv.po innehåller 64 svenska förslag och QML-sv.po 80 Qt-poster. R-källan granskades även med en separat litteralinventering som hittade 64 nycklar, samtliga täckta. Termer för brytpunkter, kapacitetstak och prognoser jämfördes mellan formuläret och R-resultaten. Datumformatets exempel behåller den notation som inmatningen använder.

## Kontroller

- GNU msgfmt, 64 native R-uppslag, två sprintf-fall och 80 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 0 varningar för 144 poster. Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.
- build.py återskapar katalogerna från TSV-filerna. make-catalog.py skapar granskningskatalogen.
- Fullständig JASP-körning har inte gjorts. Automatisk validering bevisar inte alla formuleringars riktighet.

Projektets översättningsguide anger att po/ och kompilerade kataloger genereras via Weblate. Inga genererade filer i projektet ändrades och ingen uppladdning eller PR gjordes för detta underlag.
