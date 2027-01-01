# xemu – svensk inmatningsvy

32 fasta etiketter kompletterades i XUI:s inmatningsmappning, inklusive tabellrubriker och instruktionen för ombindning. Knapparnas bokstavsbeteckningar och SDL:s egna tangentnamn lämnas oförändrade. Ändringen skickades till [PR 2837](https://github.com/xemu-project/xemu/pull/2837).

Grenen rebaserades mot upstream-revisionen i upstream.txt. commit.txt och change.patch anger den nya ändringen.

Gettext-extraktion hittade samtliga 32 nya poster. Msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen kördes. Lint gav 0 fel och varningar. Fem omgångar av kataloguppslag och ett fristående C++-test av etiketterna passerade. Fullständig xemu-byggnad och visuell kontroll av denna revision återstår.
