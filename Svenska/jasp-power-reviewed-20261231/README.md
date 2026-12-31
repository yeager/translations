# JASP Power – pågående svensk radgranskning

Källrevision [cc3d5b3](https://github.com/jasp-stats/jaspPower/commit/cc3d5b3bdca146e896e7f058400d8c8f03d7ba86) från PR 143.

210 av 709 R-poster och 145 av 558 unika Qt-källtexter har fått kontextgranskade svenska förslag. Qt-förslagen täcker 162 av 644 poster. Återstående värden är tomma i delkatalogerna. TSV-filerna innehåller granskningens index och svenska text. build.py återskapar katalogerna och verify.py jämför formatfält.

Granskningen omfattar bland annat design- och analyspriorfördelningar, evidenströsklar, stickprovsstorlekar och gränssnittets indata. Maskinöversatt arbetsmaterial har utelämnats eftersom det innehåller betydelsefel.

GNU msgfmt, 210 native R-uppslag, 72 sprintf-fall och 162 Qt-uppslag passerade. L10n-lint gav 0 fel och 5 interpunktionsvarningar. Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.

Ingen uppladdning eller ändring av PR:n gjordes. Projektet genererar kataloger från Weblate. Fullständig JASP-körning och granskning av återstående poster återstår.
