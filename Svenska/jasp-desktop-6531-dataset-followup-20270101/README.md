# JASP Desktop – datasetdiagnostik

[PR 6531](https://github.com/jasp-stats/jasp-desktop/pull/6531) kompletterades med en sammanhållen gettextf-sträng för felaktigt datasetval. Positionsargument bevarar de två listorna. Källfilen lästes tillbaka från den nya commiten.

Katalogen är ett svenskt förslag för ordinarie extraktion och Weblate-flöde. Genererade kataloger skickades inte till källkodsgrenen.

Patchen tillämpades i en temporär katalog och den genererade R-koden kördes i två fall med svensk katalog. Msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen kontrollerades. Fullständig Desktop-byggnad och UI-smoke-test har inte körts.
