# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **198 av 2 466** katalogposter; **2 268 återstår**. Batch 8 omfattade posterna 176–200: 19 användarsynliga strängar radgranskades, 10 rättades och 9 lämnades oförändrade. Sex GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **98 katalogposter ändrats**.

Batch 8 rättar beskrivningar av funktionsanrop, funktionsnamn, GEL:s bakåtcitattecken, variadiska argument och funktionsnoder. Källans syntax, identifierare, DocBook-markup och kodexempel bevaras. TM-träffarna bedömdes manuellt; en Genius-specifik TM-enhet lades till för rubriken ”Using Functions”. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Batch 8

- [Batchrapport](batch-2026-12-06/report-part-8.json) · [radgranskning](batch-2026-12-06/row-review-part-8.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-8.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-8.json) · [validering](batch-2026-12-06/format-validation-part-8.json)

## Batch 7

- [Batchrapport](batch-2026-12-06/report-part-7.json) · [radgranskning](batch-2026-12-06/row-review-part-7.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-7.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-7.json) · [validering](batch-2026-12-06/format-validation-part-7.json)
- [Aktuell POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med batch 7. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Hunspell flaggade `funktionsnod`, en Genius/GEL-term som dokumenteras i [undantagslistan](hunspell-undantag.md).
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion. HTTP-svarens 14 `Set-Cookie`-rader har tagits bort från de 12 arkiverade headerfilerna; inga sessionskakor sparas i underlagen. Gitleaks fann inga hemligheter i Genius-underlagen eller TMX-filen; den fullständiga arkivskanningen flaggade två dokumenterade falska positiva i oförändrade äldre filer.

## GNOME-TM

Batch 8 verifierade 19 användarsynliga käll-/målpar. Tio ändrade par uppdaterades och ett saknat Genius-specifikt par lades till; de nio oförändrade paren stämde redan. Sex kodexempel undantogs. Inga par saknas eller har fel mål. TMX: 309 970 TUs och 163 545 unika EN–SV-par. Uppdateringen är pushad till `main` och verifierad på GitHub: [`6fb3a80d172091905c05c611454a492913e32d3a`](https://github.com/yeager/swedish-tm/commit/6fb3a80d172091905c05c611454a492913e32d3a). Gitleaks fann 0 fynd i TMX-filen. Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-8.json).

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
- [Batch 8-rapport](batch-2026-12-06/report-part-8.json)
- [Batch 6 radgranskning](batch-2026-12-06/row-review-part-6.json)
- [Batch 6 rättelser](batch-2026-12-06/reviewed-changes-part-6.json)
- [Batch 6 TM-hintar](batch-2026-12-06/tm-hints-part-6.json)
- [Batch 6 validering](batch-2026-12-06/format-validation-part-6.json)
- [Batch 7 validering](batch-2026-12-06/format-validation-part-7.json)
- [Batch 8 validering](batch-2026-12-06/format-validation-part-8.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)
