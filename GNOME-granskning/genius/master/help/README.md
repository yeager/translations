# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilen `genius.xml` hämtades på nytt; SHA-256 matchar tidigare snapshot.

## Granskningsläge

Granskade **223 av 2 466** katalogposter; **2 243 återstår**. Batch 9 omfattade posterna 201–225: 17 användarsynliga strängar radgranskades, 13 rättades och 4 lämnades oförändrade. Åtta GEL-kodexempel lämnades exakt oförändrade. Kumulativt har **111 katalogposter ändrats**.

Batch 9 förbättrar förklaringar av funktionsoperationer, GEL:s avskiljaroperator och kommentarer samt modulär aritmetik. Batch 8 rättade beskrivningar av funktionsanrop, funktionsnamn, GEL:s bakåtcitattecken, variadiska argument och funktionsnoder. Källans syntax, identifierare, DocBook-markup och kodexempel bevaras. TM-träffarna bedömdes manuellt; en Genius-specifik TM-enhet lades till för rubriken ”Using Functions”. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Batch 9

- [Batchrapport](batch-2026-12-06/report-part-9.json) · [radgranskning](batch-2026-12-06/row-review-part-9.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-9.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-9.json) · [validering](batch-2026-12-06/format-validation-part-9.json)

## Batch 8

- [Batchrapport](batch-2026-12-06/report-part-8.json) · [radgranskning](batch-2026-12-06/row-review-part-8.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-8.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-8.json) · [validering](batch-2026-12-06/format-validation-part-8.json)

## Batch 7

- [Batchrapport](batch-2026-12-06/report-part-7.json) · [radgranskning](batch-2026-12-06/row-review-part-7.json) · [rättelser](batch-2026-12-06/reviewed-changes-part-7.json) · [TM-hintar](batch-2026-12-06/tm-hints-part-7.json) · [validering](batch-2026-12-06/format-validation-part-7.json)
- [Aktuell POT/PO, aktivitetssida, upstream-status och källfil](batch-2026-12-06/live-check-006/)

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar; inga nya eller borttagna fynd jämfört med batch 8. `--gtk` användes inte.
- Hunspell kördes med systemets svenska `sv_SE`-ordlista på de nya formuleringarna. Hunspell flaggade `funktionsnod`, en Genius/GEL-term som dokumenteras i [undantagslistan](hunspell-undantag.md).
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion. HTTP-svarens 14 `Set-Cookie`-rader har tagits bort från de 12 arkiverade headerfilerna; inga sessionskakor sparas i underlagen. Gitleaks-kontroll för batch 9 dokumenteras i batchrapporten. Tidigare gitleaks-körning fann inga hemligheter i Genius-underlagen eller TMX-filen; den fullständiga arkivskanningen flaggade två dokumenterade falska positiva i oförändrade äldre filer.

## GNOME-TM

Batch 9 verifierade 17 användarsynliga käll-/målpar. Tretton ändrade par uppdaterades och det saknade Genius-specifika paret ”Comments” lades till; fyra oförändrade par stämde redan. Åtta kodexempel undantogs. TMX-totalen efter inläggning: 309 970 TUs och 163 545 unika EN–SV-par. Gitleaks: 0 fynd. TMX pushades och verifierades på `main`: [`3ef2cb8341a4138a28c61526a477d0abcf7d2f30`](https://github.com/yeager/swedish-tm/commit/3ef2cb8341a4138a28c61526a477d0abcf7d2f30). Se [TM-uppdateringsrapporten](batch-2026-12-06/tm-update-part-9.json). Batch 8-uppgifterna står nedan i dess rapport.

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
