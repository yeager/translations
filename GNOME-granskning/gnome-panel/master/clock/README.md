# GNOME Panel — klockmanualen (`master/clock`)

- **Damned Lies:** [gnome-panel, master, Clock Applet Manual, svenska](https://l10n.gnome.org/vertimus/gnome-panel/master/clock/sv/)
- **Gren:** `master` (tillåten enligt granskningsomfånget).
- **Senaste POT:** hämtad 2026-12-05; POT-huvudet anger 2026-12-05 05:25 UTC. 100 meddelanden, SHA-256 `e927227378c108ef4043395b4d8af8086894a730a49b1339ffbd7855c0179754`. Jämförelse med POT:en från 2026-12-04 visar 0 ändrade källnycklar eller strängar.
- **Källkod:** `help/clock/C/index.docbook` och `help/clock/C/legal.xml` på GNOME Panel `master`, commit `d2839e19ea481ae085996f0ed9358f065a1a9459`.
- **Radgranskning:** alla 100 poster kontrollerade mot POT, DocBook-källan och GNOME:s svenska TM. 49 befintliga poster rättades; 0 nya översättningar behövdes. Inga poster är fuzzy eller oöversatta. GNOME-TM synkades med 89 översättningspar; 9 upphovspersons-, copyright- och bildreferensposter hölls utanför TM.
- **Damned Lies efter granskningen:** uppladdad 2026-12-05 via API med kommentaren ”Granskad och klar” (åtgärd `1583973`). API, aktivitetssida och sammanfogad PO verifierar 100/0/0; den sammanfogade filen matchar den granskade PO:n.

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd; 100 översatta meddelanden.
- `l10n-lint --language sv --reference` (utan `--gtk`): 0 fel, 0 varningar, 0 övriga notiser.
- Egen kontroll av PO/POT-nycklar, markup, DocBook-placeholders, platshållare och radbrytningar: 0 avvikelser. Gitleaks fann inga läckor i granskningsarkivet eller TMX-filen.
- `hunspell -d sv_SE -l`: 37 unika signaler granskade. Alla är metadata, namn, licenstermer, identifierare eller korrekta sammansättningar; se [Hunspell-undantag](hunspell-exceptions-2026-12-04.md).

## Filer

- [Original PO](gnome-panel.clock.master.sv.original.po)
- [Granskad PO](gnome-panel.clock.master.sv.reviewed.po)
- [Unified diff](gnome-panel.clock.master.sv.review.diff)
- [Senaste POT](gnome-panel.clock.master.latest-2026-12-05.pot) · [POT från föregående granskning](gnome-panel.clock.master.latest-2026-12-04.pot)
- [Radprotokoll för samtliga 100 poster](review-audit.tsv)
- [Uppladdningskvittens](upload-result-2026-12-05.json) · [Efterkontroll](post-upload-verification-2026-12-05.json) · [Aktivitetssida efter uppladdning](activity-2026-12-05-after-upload.html) · [Sammanfogad PO](gnome-panel.clock.master.action-merged-2026-12-05.po)
- [Valideringsresultat](structural-validation.json) · [l10n-lint](l10n-lint.json) · [källproveniens](source-provenance.json) · [TM-synk](tmx-update-report.json)

Granskningen är uppladdad till Damned Lies. Den väntar på fortsatt hantering i GNOME:s arbetsflöde.

TM-ändringen pushades direkt till `main` i `github/yeager/swedish-tm` i commit `a8a589a66f6fc3a476df32c9563efc5ea00c6df1`; TMX-SHA-256: `4a4c2d6ce4b9682c1aca24c623403e4ddfd4b855bc011eefed431146b336d7c9`.
