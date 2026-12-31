# JASP Learn Stats – svensk granskning

Lokalt underlag för [PR 194](https://github.com/jasp-stats/jaspLearnStats/pull/194), revision ef07a402ae26edd7cf33898217a14a5f8fb62a09.

R-sv.po innehåller 200 extraherade poster och åtta kompletterande exakta gettext-strängar. En separat kontroll av R-kodens litterala anrop hittade 200 nycklar, samtliga täckta. QML-sv.po innehåller 318 kontextposter för 207 unika källtexter.

Granskningen omfattar bland annat effektstorlekar, beslutsträdet för statistiska test och diagramtexter. layout-sv.json bevarar radbrytningar som används i figurer och beslutsträd. build.py återskapar katalogerna från TSV-filerna och kompletteringarna i supplement.json.

## Kontroller

- GNU msgfmt och formatjämförelsen passerade.
- 208 native R-uppslag, 40 sprintf-fall och 318 Qt-uppslag passerade.
- L10n-lint gav 0 fel och 2 varningar för svenska förkortningar.
- Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.
- Fullständig JASP-körning har inte gjorts. Ingen Weblate-uppladdning gjordes. Projektets genererade kataloger lämnades orörda enligt dess översättningsguide.
