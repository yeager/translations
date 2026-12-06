# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **173 av 2 466** katalogposter; **2 293 återstår**. Batch 7 omfattade posterna 151–175: 21 användarsynliga strängar radgranskades, 8 rättades och 13 lämnades oförändrade. Fyra GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **88 katalogposter ändrats**.

Batch 7 rättar text om GEL-specialvärdet `null`, variabelvärden och tilldelning. Specialvärden, funktionsnamn, metavariabler, DocBook-markup och kodexempel bevaras. Alla TM-träffar kontrollerades mot hjälptextens sammanhang. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Batch 7

- [Batchrapport](batch-2026-12-06/report-part-7.json) · [radgranskning](batch-2026-12-06/row-review-part-7.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-7.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-7.json) · [validering](batch-2026-12-06/format-validation-part-7.json)
- [Aktuell POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med batch 6. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Hunspell flaggade `GoldenRatio` och `null`, som är GEL-identifierare och tekniska värden, samt de sedan tidigare dokumenterade sammansättningarna `escape-sekvenser`, `escape-sekvenserna` och `exponentmarkör`; se [undantagslistan](hunspell-undantag.md).
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion. HTTP-svarens 14 `Set-Cookie`-rader har tagits bort från de 12 arkiverade headerfilerna; inga sessionskakor sparas i underlagen. Gitleaks fann inga hemligheter i Genius-underlagen eller TMX-filen; den fullständiga arkivskanningen flaggade två dokumenterade falska positiva i oförändrade äldre filer.

## GNOME-TM

Batch 7 verifierade 21 användarsynliga käll-/målpar. De 8 ändrade paren skrevs över med granskad text; 13 oförändrade par stämde redan. Fyra kodexempel undantogs. Inga nya enheter, saknade par eller felaktiga träffar hittades. TMX: 309 969 TUs och 163 545 unika EN–SV-par. Uppdateringen är pushad till `main` och verifierad på GitHub: [`b88dd852353afd91716eeff352a1c8dc7606214a`](https://github.com/yeager/swedish-tm/commit/b88dd852353afd91716eeff352a1c8dc7606214a). Gitleaks fann 0 fynd i TMX-filen. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-7.json).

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
- [Batch 7-rapport](batch-2026-12-06/report-part-7.json)
- [Batch 6 radgranskning](batch-2026-12-06/row-review-part-6.json)
- [Batch 6 rättelser](batch-2026-12-06/reviewed-changes-part-6.json)
- [Batch 6 TM-hintar](batch-2026-12-06/tm-hints-part-6.json)
- [Batch 6 validering](batch-2026-12-06/format-validation-part-6.json)
- [Batch 7 validering](batch-2026-12-06/format-validation-part-7.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)
