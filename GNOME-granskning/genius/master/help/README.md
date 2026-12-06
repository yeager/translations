# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Aktuell POT hämtades igen 2026-12-05 23:58 UTC; 2 466 poster. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`. Hashen är oförändrad från den föregående hämtningen.
- Aktuell svensk PO: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning av Anders Jonsson 2026-12-01 (åtgärd 307052); sammanslagen förhandsvisning: 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747), verifierad på nytt 2026-12-05.

## Granskningsläge

Granskade **48 av 2 466** katalogposter; **2 418 återstår**. Den här batchen omfattade posterna 26–50: 24 användarsynliga strängar radgranskades, 15 rättades och 9 lämnades oförändrade. En extern bildreferens granskades som resursidentifierare och lämnades exakt oförändrad. I föregående batch granskades 21 poster, varav 12 översättningar rättades, 3 lämnades oförändrade och 6 metadatafält granskades. Tillsammans med de två tidigare GFDL-rättelserna är **29 katalogposter ändrade**.

Rättelserna i den här batchen omfattar Genius-menyposten, startinstruktioner, fönstrets beskrivning, menyer och kommandon. Identifieraren `<command>load</command>` bevaras. GNOME:s kategoriterm `Office` följer den etablerade svenska översättningen **Kontor**. Projekttermerna finns i [GNOME:s terminologilista](../../../TERMINOLOGI.md). `Last-Translator` är `Daniel Nylander <gnome@danielnylander.se>`.

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Validering

- POT/PO-nycklar: `msgcmp` godkänd mot den nyhämtade POT-filen.
- `msgfmt --check --check-format`: godkänd, 2 466 meddelanden.
- Egen kontroll av markup, platshållare och acceleratorer: inga avvikelser i batcherna.
- `l10n-lint --language sv`: 0 fel. Batch 2 har 52 varningar jämfört med 53 i basfilen; ingen ny varning, en tidigare markupvarning försvann. Ett nytt informationsfynd om gränstecken vid `<application>`-namnet dokumenterades; inga formatproblem. `--gtk` användes inte.
- `hunspell-sv` kördes på ändrade svenska texter. Undantag för licensnamn, `GMP`/`GUI`/`STEM`, kommandona `gnome-genius` och `load` samt den korrekta sammansättningen `titellist` finns i [undantagslistan](hunspell-undantag.md).

## GNOME-TM

För batch 2 verifierades 24 innehållspar: 6 lades till, 14 befintliga Genius-poster uppdaterades och 4 var redan korrekta. Inga saknade eller felaktiga par återstår. Batch 1 finns separat i dess batchrapport. TMX omfattar nu 309 969 TUs och 163 545 unika EN–SV-par; Genius har 2 423 TUs. SHA-256: `4765314793087fb175659fe3ead35fb21c12bd17269b3cf329e166052f96ef16`. Commit [`3f1db04479a46d9628a5c65599da3aad30dc244b`](https://github.com/yeager/swedish-tm/commit/3f1db04479a46d9628a5c65599da3aad30dc244b) är pushad till `main`.

## Filer

- [Basfil före lokal granskning](genius.master.help.sv.original.po)
- [Granskad arbetsfil](genius.master.help.sv.reviewed.po)
- [Unified diff](genius.master.help.sv.review.diff)
- [Batch 1-rapport](batch-2026-12-06/report.json)
- [Batch 2-rapport](batch-2026-12-06/report-part-2.json)
- [Batch 2 radgranskning](batch-2026-12-06/row-review-part-2.json)
- [Batch 2 rättelser](batch-2026-12-06/reviewed-changes-part-2.json)
- [Senaste POT/PO och activity-snapshot](batch-2026-12-06/)
