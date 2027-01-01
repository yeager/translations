# Luft – svensk kvalitetskontroll

Ögonblicksbilden från Babblebird innehåller 9 605 poster i 40 områden. Fluent-parsern fann inga avvikelser i variabler eller referenser. Elva poster hade ingen fristående text för språkverktygen. Gettext-kontrollen passerade.

L10n-lint kördes på 9 594 textposter och gav 0 fel och 345 varningar. Kontrollen sammanfogar pluralalternativ och attribut, vilket kan ge falska träffar. Swedish FOSS Terminology gav 1 751 kandidater och TM-sökningen 25 462 träffar. Dessa har inte alla bedömts manuellt.

För en andra språkgranskning renderades variabler som X och alternativ separerades. Svlang gav två interpunktionsträffar i den representationen. De gäller en filsökväg och sammanfogade Fluent-villkor. Svengelska gav en träff i en GitHub-adress. Hunspell-rapporterna innehåller även namn och facktermer.

build.py, render-check-text.py, check-terms.py och check-tm.py beskriver hur underlagen skapades. Rapporterna ersätter inte semantisk granskning.
