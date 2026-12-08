# VBA-M wxvbam – radgranskning pågår (2026-12-08)

- Transifex-resursen innehåller 1 245/1 245 svenska översättningar, 0 tomma och 0 markerade granskade vid aktuell export.
- 50 första raderna har lästs rad för rad mot aktuell wxvbam-källkod; tidigare publicerade 79 fixar kontrollerades mot ID och lämnades orörda.
- 44 nya översättningar har skickats via Transifex API och lästs tillbaka exakt.
- Aktuell upstream-PO och API-export matchade före ändringarna: 1 245/1 245 källor och mål.
- `l10n-lint` för hela uppdaterade katalogen: 0 fel, 0 varningar. `svlang skrivregler`: 0 fynd i batchen. Platshållare, radbrytningar och tabbar matchar källan.
- `hunspell-sv`, `swedish-foss-terminology` och `swedish-tm` användes som stöd; egennamn, emulatorformat och kommando-/snabbtangentsyntax behölls enligt kontext.
- API-markering som granskad avslogs med HTTP 403 (`permission_denied`). Endast textändringarna är bekräftade; projektets granskningsflaggor står kvar på 0.

Den fullständiga granskningen av de återstående raderna fortsätter. Underlag: `before.json`, `after-batch-001.json`, `batch-001-proposal.json`, `batch-001-readback.json`, `after-batch-001.sv.po` och linterresultat.
