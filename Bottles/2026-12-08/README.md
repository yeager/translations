# Bottles – svensk lokalisering (2026-12-08)

Den svensk PO-katalogen granskades lokalt och integrerades direkt i `yeager/Bottles` på `main`. Den tidigare grenen `swedish-translation-complete` hade en enda commit och ändrade bara `po/sv.po`.

Granskningen slutförde den fuzzy strängen `Bottle Name` som **Flasknamn**, kompletterade nio tomma översättningar, rättade formuleringar och behöll alla kommandovariabler exakt som i källan. `Steam Runtime` blev inte felaktigt översatt till Steam-klienten.

Kontroller:
- `msgfmt --check`: 676 översatta meddelanden, inga syntax- eller platshållarfel.
- `l10n-lint --terminology`: 0 fel och 14 varningar i befintliga katalogsträngar; inga varningar för de nya översättningarna.
- `svlang consistency`: konsekvent terminologi.
- `hunspell-sv`: granskade ordträffar var produktnamn, kod eller kommandosyntax.
- `swedish-tm`: sökning i Crowdins TM gav inga relevanta exakta träffar.
- `swedish-foss-terminology`: bekräftade `Bottle` → `flaska`; patch-/runtime-termer bedömdes i Bottles tekniska sammanhang.

PO-kopia: [`sv.po`](./sv.po)
