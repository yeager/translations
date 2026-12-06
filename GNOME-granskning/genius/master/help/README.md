# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **148 av 2 466** katalogposter; **2 318 återstår**. Batch 6 omfattade posterna 126–150: 16 användarsynliga strängar radgranskades, 10 rättades och 6 lämnades oförändrade. Nio GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **80 katalogposter ändrats**.

Batch 6 rättar text om rationella, komplexa och booleska tal samt GEL-strängar. `true`, `false`, funktionsnamn, escape-sekvenser, DocBook-markup och källans kodexempel bevaras. Escape-sekvens följer den GNOME-specifika terminologilistan. Alla TM-hintar granskades manuellt. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med batch 5. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Tre korrekta tekniska sammansättningar saknas i ordlistan: `escape-sekvenser`, `escape-sekvenserna` och `exponentmarkör`; de är dokumenterade i [undantagslistan](hunspell-undantag.md).
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion.

## GNOME-TM

Batch 6 verifierade 16 användarsynliga käll-/målpar. De 10 ändrade paren finns redan i Genius-gruppen och skrevs över med den granskade svenska texten; sex oförändrade par är redan korrekta. Nio GEL-kodexempel undantogs. Inga nya TM-enheter eller saknade par tillkom. TMX: 309 969 TUs och 163 545 unika EN–SV-par. Uppdateringen är pushad till `main` och verifierad på GitHub: [`35b619fb2e3a74299714b50ca361eed6d0381575`](https://github.com/yeager/swedish-tm/commit/35b619fb2e3a74299714b50ca361eed6d0381575). SHA-256: `759e971f107b80cbaf83040532dbaa32e3399a51858e13113bc08be8182ba006`. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-6.json).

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
- [Batch 5-rapport](batch-2026-12-06/report-part-5.json)
- [Batch 5 radgranskning](batch-2026-12-06/row-review-part-5.json)
- [Batch 5 rättelser](batch-2026-12-06/reviewed-changes-part-5.json)
- [Batch 5 TM-hintar](batch-2026-12-06/tm-hints-part-5.json)
- [Batch 5 validering](batch-2026-12-06/format-validation-part-5.json)
- [Batch 6-rapport](batch-2026-12-06/report-part-6.json)
- [Batch 6 radgranskning](batch-2026-12-06/row-review-part-6.json)
- [Batch 6 rättelser](batch-2026-12-06/reviewed-changes-part-6.json)
- [Batch 6 TM-hintar](batch-2026-12-06/tm-hints-part-6.json)
- [Batch 6 validering](batch-2026-12-06/format-validation-part-6.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-005/)
