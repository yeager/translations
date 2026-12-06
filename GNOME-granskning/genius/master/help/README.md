# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **98 av 2 466** katalogposter; **2 368 återstår**. Batch 4 omfattade posterna 76–100: 21 användarsynliga översättningar radgranskades, 13 rättades och 8 lämnades oförändrade. Fyra externa bildreferenser med filnamn och kontrollsumma granskades och lämnades exakt oförändrade. Kumulativt har **57 katalogposter ändrats**.

Batch 4 rättar instruktioner för ominläsning från disk, grafritning, linje- och parametriska grafer, och inställningar för etiketter och intervall. UI-etiketter följer Genius-gränssnittets svenska PO, till exempel `Skapa graf`, `Graf`, `Passa till beroende axel`, `Teckenförklaring` och `Axelrubriker`. Källans `LinePlot`, `LinePlotParametric` och `LinePlotCParametric`-identifierare bevaras. Alla 21 TM-träffar granskades manuellt. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar (samma antal som batch 3); inga nya varningar. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna; inga okända ord återstod efter att kod, filnamn och tekniska identifierare uteslutits.
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion.

## GNOME-TM

Batch 4 verifierade 21 användarsynliga käll-/målpar. Alla 13 ändrade par fanns redan i Genius-gruppen och skrevs över med den granskade svenska texten; åtta oförändrade par var redan korrekta. Inga nya TM-enheter eller saknade par återstår. TMX: 309 969 TUs och 163 545 unika EN–SV-par. Uppdateringen är pushad till `main` och verifierad på GitHub: [`3a402143366fb4351f0388682b6d42966904e20f`](https://github.com/yeager/swedish-tm/commit/3a402143366fb4351f0388682b6d42966904e20f). SHA-256: `901890962153ee9350e8912abd6e91c9201e0e451fdb9538c86ce53f31d75a04`.

## Filer

- [Basfil före lokal granskning](genius.master.help.sv.original.po)
- [Granskad arbetsfil](genius.master.help.sv.reviewed.po)
- [Unified diff](genius.master.help.sv.review.diff)
- [Batch 1-rapport](batch-2026-12-06/report.json)
- [Batch 2-rapport](batch-2026-12-06/report-part-2.json)
- [Batch 3-rapport](batch-2026-12-06/report-part-3.json)
- [Batch 4-rapport](batch-2026-12-06/report-part-4.json)
- [Batch 4 radgranskning](batch-2026-12-06/row-review-part-4.json)
- [Batch 4 rättelser](batch-2026-12-06/reviewed-changes-part-4.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-003/)
