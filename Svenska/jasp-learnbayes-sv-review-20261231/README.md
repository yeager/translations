# JASP Learn Bayes – svensk delgranskning

[PR 345](https://github.com/jasp-stats/jaspLearnBayes/pull/345) kontrollerades vid huvud 0fae67e2ccb9b69855a1ef5bc2e78220a77c19ea. JASP:s extraktionsfunktion från jasp-actions 7abda29a4c11af777d0ade91213ae2fc0680fd18 gav 381 R-poster.

289 poster har svenska granskningsförslag i R-sv-partial.po. De omfattar etiketter, felmeddelanden och ett urval av förklaringar. Återstående 92 längre texter redovisas i remaining.json och lämnas tomma i PO-filen. QML ingår inte i denna delgranskning. Katalogen är ofullständig och ska inte importeras över befintliga översättningar.

## Kontroller

build.py kontrollerar formatmarkörer och HTML-taggar för de svenska förslagen. Msgfmt och 289 uppslag i native R passerade. L10n-lint gav 0 fel och 10 varningar. Svlang, hunspell-sv, svensk FOSS-termbank och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar. Verktygens term- och språkförslag kräver kontextuell bedömning.

## Underlag

reviewed.tsv, reviewed-prose.json och long-0.txt innehåller förslagen. Kör python3 build.py för att återskapa delkatalogen. source.pot kommer från projektets extraktion vid angiven PR-revision. Ingen Weblate-uppladdning gjordes och inget i PR:n ändrades. Fullständig JASP-körning har inte gjorts.
