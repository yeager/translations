# JASP Learn Bayes – svensk granskning

Lokalt översättningsunderlag för jasp-stats/jaspLearnBayes PR 345, revision 0fae67e2ccb9b69855a1ef5bc2e78220a77c19ea.

- R-sv.po innehåller 381 poster från JASP:s R-extraktion.
- QML-sv.po innehåller 209 unika Qt-källsträngar som förekommer på 359 ställen.
- source.pot och QML-source.pot är källunderlaget. catalog.po är en sammanslagen granskningskopia med separata kontextmarkörer.
- build.py och qml-build.py bygger katalogerna från de lokalt granskade tabellerna. extract.R använder JASP:s extraktionsskript.
- gettext-formatkontroll, native R-uppslag (381), sprintf (124) och Qt-uppslag (359) passerade. Fullständig körning i JASP har inte genomförts.
- l10n-lint kontrollerade 740 förekomster med 0 fel och 14 varningar om främst skiljetecken. svlang, hunspell-sv, svensk FOSS-terminologi och svensk TM kontrollerades också. Resultat finns i granskningsfilerna. Ordlisteträffar och terminologiträffar kräver mänsklig bedömning.
- Underlaget är ett lokalt utkast. Ingen ändring har skickats till PR:n eller installerats i JASP.
