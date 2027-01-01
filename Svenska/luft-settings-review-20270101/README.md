# Luft – svenska inställningar

26 poster kontrollerades i Babblebirds officiella översättningsgränssnitt och lästes därefter tillbaka via det publika API:t. 15 poster har status translated och är inte inaktuella. 11 har fortfarande status review och stale. De senare behöll tidigare formuleringar vid granskningen och ska inte räknas som godkända i tjänsten.

verification.json innehåller källtext, svensk text, fil och status vid återläsningen. verify.py kan upprepa läsningen. Ingen separat PR skapades.

## Språkkontroller

Svlang, hunspell-sv, l10n-lint, msgfmt, Swedish FOSS Terminology och svenska översättningsminnen kördes på urvalet. Källornas Fluent-inledningar har tagits bort i kontrollkopian. L10n-lint gav 0 fel och 3 varningar. Två gäller interpunktion och en gäller längd. De behöver bedömas i sammanhanget. Hunspell flaggade engelska ord inuti platshållare samt LocalSend. Kontrollerna bevisar inte semantisk riktighet eller godkännande i tjänsten.
