# JASP Power – svensk katalog

Lokalt granskningsunderlag för [PR 143](https://github.com/jasp-stats/jaspPower/pull/143), revision cc3d5b3bdca146e896e7f058400d8c8f03d7ba86.

R-sv.po innehåller 709 extraherade poster och sex kompletterande exakta gettext-strängar. En separat litteralinventering hittade 709 R-nycklar, samtliga täckta. Fyra pluralposter har båda svenska formerna. QML-sv.po innehåller 644 kontextposter för 558 unika källtexter.

Granskningen omfattar bland annat Bayesfaktordesign, sekventiella designer, stoppgränser, styrkeanalyser och överlevnadsanalys. TSV-filerna innehåller svenska förslag, plural-sv.tsv pluralformerna och supplement.json de ytterligare R-strängarna. build.py återskapar katalogerna. Källunderlaget finns i R-source.pot och QML-source.ts.

## Kontroller

- GNU msgfmt och formatjämförelsen passerade.
- 723 native R-uppslag, 235 sprintf-fall och 644 Qt-uppslag passerade.
- L10n-lint kontrollerade 1 359 poster och gav 0 fel och 26 varningar, huvudsakligen interpunktion och versalisering. En varning gäller identiska svenska pluralformer för ”försök”.
- Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Träffarna är granskningsstöd. Gitleaks fann inga träffar.

Fullständig JASP-körning har inte gjorts. Förslagen har inte laddats upp till Weblate. Projektets genererade kataloger har lämnats orörda enligt dess översättningsguide.
