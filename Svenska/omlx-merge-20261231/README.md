# oMLX svensk lokalisering

PR [6140](https://github.com/jundot/omlx/pull/6140) uppdaterades med en sammanfogning av upstream och den befintliga svenska grenen. Commit och verifierade filhashar redovisas i result.json och changes.patch.

Katalogerna för macOS och webb jämfördes strukturellt. Borttagna upstream-nycklar återinfördes inte. Nya engelska webbsträngar översattes och ändrade källtexter granskades. Swift och Xcode kunde inte byggas på Linux.

QA omfattade formatmarkörer, nyckeltäckning, plist, msgfmt, l10n-lint, svlang, hunspell, svensk termbank och översättningsminne. l10n-lint rapporterade 0 fel och 37 varningar, huvudsakligen interpunktion och längd. Automatiska träffar kräver kontextuell bedömning. Kontrollen av engelska macOS-värden omfattar endast uttryckligen lagrade engelska värden.
