# JASP Meta-Analysis – granskning av PR 509

[PR 509](https://github.com/jasp-stats/jaspMetaAnalysis/pull/509), revision 7841cac890eaa0ce09eff9f6fb8ad7292fe85f4d.

Granskningen omfattar de tre ändrade översättningsnycklarna och nio närliggande etiketter. Matristiteln behöver båda formatargumenten. CFI är rätt för måttet i SEM-tabellen. Potensfunktionen behöver en egen nyckel skild från den allmänna etiketten Power. Projektets pot-mall innehöll ännu de äldre nycklarna vid granskningen.

Build.py skapar den fokuserade svenska katalogen. Detta är ett förslag för PR-ändringarna, inte en komplett översättning av modulen.

## Kontroller
- Msgfmt, 12 R-uppslag och ett sprintf-fall godkändes.
- L10n-lint gav 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-foss-terminology och swedish-tm kördes som stöd. Gitleaks fann inga träffar.
- Ingen uppladdning eller ändring av projektets genererade kataloger gjordes. Fullständig JASP-körning har inte verifierats.
