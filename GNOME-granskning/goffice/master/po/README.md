# GOffice — master/po (sv)

- Status: **Granskning pågår**. Inget har skickats till Damned Lies.
- Aktivitet: <https://l10n.gnome.org/vertimus/goffice/master/po/sv/>.
- Senaste master-POT hämtad 2026-12-07 och verifierad igen 2026-12-08: 1 825 aktiva strängar; SHA-256 `d00c869b9a23eb891efbf67f5dab3e23e1a08fd7c141d2757177a970ca9d37d2`.
- Källkod: `master`, commit `3d9fd73c7b56652d5604c322d701b1f5e7f56e70`; oförändrad vid dagens verifiering.
- Damned Lies: 1 823 översatta, 2 fuzzy, 0 oöversatta. Den granskade filen: 1 825 översatta, 0 fuzzy, 0 oöversatta.
- **488 av 1 825 poster är radgranskade; 1 337 återstår.** Batch 012 granskade 40 kontextmedvetna poster: 13 befintliga översättningar rättades och 27 godkändes utan ändring. Totalt skiljer 276 svenska översättningar från live-PO; 2 fuzzy poster har lösts och inga nya översättningar behövdes.
- Validering: `msgfmt --check --check-format`, `msgcmp --use-fuzzy` och egen kontroll av platshållare, markup, URL:er, radbrytningar, acceleratorer och enumvärden godkända. `l10n-lint` för batch 012: 0 fel och 0 varningar; full fil: 0 fel och 1 dokumenterad varning om den officiella valutabenämningen “Sierra Leone, leone”. Hunspell-SV:s träffar för pseudo-3D-axeln dokumenteras i undantagslistan.
- Granskningsmanifestet har nu `msgctxt` per rad. Manifestet matchar 488 unika käll-/kontextposter; ändringslistan matchar exakt 276 faktiska översättningsskillnader mot live-PO.
- GNOME-TM: 487 unika granskade käll-/målpar verifierade i `gnome:reviewed/goffice/master/po`; batch 012 lade till 40 nya granskningspar och rättade 13 befintliga `gnome:goffice`-baspar. TMX: 328 510 enheter, 165 511 unika EN–SV-par, SHA-256 `75d745a2c84e663d3db1d28127abfed7a518b8c7e4ab544bb6644165daa7b9ef`. Pushad direkt till `main`, commit `30225ab2246d8f736b03768326e1a2145f934a53`; fjärrref verifierad. Inget är uppladdat till Damned Lies.
- Filer: [original](goffice.master.sv.original-2026-12-07.po), [granskad fil](goffice.master.sv.reviewed-2026-12-08.po), [diff](goffice.master.sv.review-2026-12-08.diff), [ändringslista](changed-entries-2026-12-07.tsv), [kontextmedvetet granskningsmanifest](reviewed-entries-2026-12-07.tsv), [batch 012](batch-012-reviewed-2026-12-08.tsv), [validering](batch-012-validation-2026-12-08.json), [Hunspell-undantag](hunspell-sv-undantag-2026-12-07.md), [statistik](stats-2026-12-08.json).
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Batch 011 — 2026-12-08

41 poster om etiketter och egenskaper för text, diagramposition, färgrutor och regression radgranskades mot POT och aktuell GOffice-källkod. 19 översättningar rättades; 22 befintliga formuleringar godkändes. Rättningar omfattade `_Plot Type` → `_Diagramtyp`, naturligare villkorsbeskrivningar, radbrytning, HTML-liknande markup, determinationskoefficienten, färgrutors storlek/mellanrum samt positionsnamn. De tekniska enumvärdena `center`, `left`, `right` och `fill` behölls exakt. `None` med kontexten `underline` granskades separat och ändrades från `Inget` till `Ingen`. `msgfmt`, `msgcmp`, batchens `l10n-lint`, Hunspell-SV och skyddat-innehållskontroller passerar.

## Batch 007 — 2026-12-08

40 nya rader om 3D-axelinställningar, polära enheter och skalning radgranskades mot POT och aktuell GOffice-källkod. 16 befintliga formuleringar rättades, bland annat `Field of view` → `Synfält`, `Grads` → `Gon`, axelavbildningar och felplacerade acceleratorer; 24 översättningar godkändes. l10n-lint: 0 fel och 1 dokumenterad varning om den korrekta sammansättningen `Sierra Leone, leone`; accelerator-markörernas medvetna flytt rapporteras endast informativt. Hunspell-SV markerade `taltyp`, en korrekt svensk sammansättning som lagts till i undantagslistan. `msgfmt --check --check-format`, `msgcmp --use-fuzzy` och egen kontroll av platshållare, markup, radbrytningar och acceleratorantal passerar. TMX-batchen lades in och XML samt exakt 287-parsmatchning mot manifestet verifierades.

## Batch 010 — 2026-12-08

40 nya rader om färgskalans riktning och tjocklek, grafobjektets egenskaper, rutnätslinjer och diagramguiden radgranskades mot aktuell POT och GOffice-källkod. 19 befintliga översättningar rättades, bland annat riktningstexter, tjocklek, axelreferens, logisk grafstorlek och diagramguidens steg; 21 översättningar godkändes. `Is-minor` lokaliserades som Mindre rutnätslinje eftersom källkoden visar att egenskapen är en boolesk flagga på en enskild mindre rutnätslinje. l10n-lint: 0 fel och 1 dokumenterad varning om den officiella valutabenämningen Sierra Leone, leone. Hunspell-SV:s markeringar för pseudo-3D-axeln och renderaren dokumenterades. msgfmt, msgcmp och formatkontroller passerar. Se `batch-010-validation-2026-12-08.json`.

## Batch 009 — 2026-12-08

40 nya rader om axlarnas mindre skalstreck, 3D-diagramroller, kardinalitet och diagramrutnät radgranskades mot POT och aktuell GOffice-källkod. 19 befintliga översättningar rättades, bland annat marginalen vid axeln, axel-ID, slutgräns, 3D-beteckningar och de synliga egenskapsnamnen `xpos`/`ypos`; 21 översättningar godkändes. De synliga etiketter som motsvarar tekniska GObject-egenskaper översattes till X-position och Y-position, medan källkodens identifierare lämnades orörda. l10n-lint: 0 fel och 1 varning om den officiella valutabenämningen Sierra Leone, leone; övriga informationsnotiser omfattar naturlig frågeinterpunktion. Hunspell-SV:s markeringar för Pseudo-3D-axel, XY/YZ/ZX-bakplan och böjningarna av rityta dokumenterades. msgfmt, msgcmp och formatkontroller passerar. Se `batch-009-validation-2026-12-08.json`.

## Batch 008 — 2026-12-08

40 nya rader om axelinställningar, färgkartor och axellinjer radgranskades mot POT och aktuell GOffice-källkod. 33 befintliga formuleringar rättades, bland annat beskrivningen av var axeln korsar den andra, skalningsmått, färgkartor, huvudrutnät och mindre skalstreck; 7 översättningar godkändes. l10n-lint: 0 fel och 1 dokumenterad varning om den korrekta sammansättningen Sierra Leone, leone. Hunspell-SV markerade XL-format och ritytan, båda dokumenterade tekniska/korrekta sammansättningar. msgfmt, msgcmp och formatkontroller passerar. GNOME-TM batch 010 uppdaterades med 407 verifierade par, 40 nya GOffice-par och 17 korrigerade baspar; TMX pushades till GitHub main som commit 772d7dc5.

## Batch 012 — 2026-12-08

40 poster om GOffice-objektens position, diagramaxlar och stilinställningar radgranskades mot dagens verifierade master-POT och källkontext. 13 befintliga formuleringar rättades, bland annat objektets numeriska ID, automatisk placering, avstånd mellan diagram, färgaxel och pseudo-3D-axel; 27 översättningar godkändes. TRUE/FALSE är avsiktligt lokaliserade i källan och behölls som SANT/FALSKT. `msgfmt --check --check-format`, `msgcmp --use-fuzzy`, l10n-lint och skyddat-innehållskontroller passerar. Hunspell-SV:s pseudo-3D-sammansättningar dokumenterades.
