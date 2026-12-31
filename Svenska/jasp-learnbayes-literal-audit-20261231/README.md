# JASP Learn Bayes – svensk granskning med exakta R-strängar

Underlaget gäller [PR 345](https://github.com/jasp-stats/jaspLearnBayes/pull/345), revision 0fae67e2ccb9b69855a1ef5bc2e78220a77c19ea.

En separat genomgång av R-kodens bokstavliga gettext- och gettextf-argument hittade 393 unika strängar. Projektets extraktion ger 381 poster men missar även anrop i nästlade uttryck och normaliserar blanksteg. R-sv-full.po kompletterar därför R-sv.po med 25 exakta källsträngar. Katalogen innehåller också 13 extraherade poster som inte förekommer som direkta litterala argument i denna kontroll. Alla 393 litterala strängar ingår i de 406 testade uppslagen.

QML-sv.po innehåller 359 Qt-poster med bevarad kontext. R-sv-full.po är ett lokalt granskningsunderlag. Den extra katalogen kan inte utan vidare importeras i Weblate eftersom dess källmall styr vilka poster som finns där. Projektets genererade kataloger har lämnats orörda.

## Kontroll

- literal-audit.R läser R-koden och skriver en längdprefixad UTF-8-lista. literal-keys.json är den kontrollerade listan.
- Kör build.py, qml-build.py och supplement.py för att bygga katalogerna från underlaget.
- GNU msgfmt, 406 native R-uppslag, 132 sprintf-fall och 359 Qt-uppslag passerade.
- L10n-lint kontrollerade 765 poster och gav 0 fel och 14 varningar. Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.
- Full JASP-körning och uppladdning till Weblate har inte gjorts. Den manuella kontrollen av extraherade och kompletterande texter är ett utkast för vidare granskning.
