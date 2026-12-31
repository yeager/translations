# JASP Equivalence T-Tests – svensk granskning

Lokalt underlag för [PR 258](https://github.com/jasp-stats/jaspEquivalenceTTests/pull/258), revision 9c9e140859172143f33aec672821cdabb4977732.

R-sv.po innehåller 59 extraherade poster och tre kompletterande exakta gettext-strängar för inom, utanför och alla. En separat litteralinventering hittade 62 R-nycklar, samtliga täckta. QML-sv.po innehåller 153 kontextposter för 64 unika källtexter.

Granskningen omfattar klassiska och bayesianska ekvivalenstest, intervallgränser, prior- och posteriorfördelningar samt diagramtexter. build.py återskapar katalogerna från TSV-filerna och supplement.json.

## Kontroller

- GNU msgfmt och formatjämförelsen passerade.
- 62 native R-uppslag, 12 sprintf-fall och 153 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 0 varningar. Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.
- Fullständig JASP-körning har inte gjorts. Förslagen har inte laddats upp till Weblate och projektets genererade kataloger har lämnats orörda.
