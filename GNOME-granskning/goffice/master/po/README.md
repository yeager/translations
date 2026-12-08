# GOffice — master/po (sv)

- Status: **Externt blockerad**. Damned Lies aktivitetssida visar att Anders Jonsson reserverade modulen 2026-11-20 04:39 UTC; reservationen visas fortfarande aktiv vid kontroll 2026-12-08 03:00 UTC. Inget har skickats till Damned Lies.
- Aktivitet: <https://l10n.gnome.org/vertimus/goffice/master/po/sv/>.
- Senaste master-POT hämtad 2026-12-07 och verifierad igen 2026-12-08: 1 825 aktiva strängar; SHA-256 `d00c869b9a23eb891efbf67f5dab3e23e1a08fd7c141d2757177a970ca9d37d2`.
- Källkod: `master`, commit `3d9fd73c7b56652d5604c322d701b1f5e7f56e70`; oförändrad vid dagens verifiering.
- Damned Lies: 1 823 översatta, 2 fuzzy, 0 oöversatta. Den granskade filen: 1 825 översatta, 0 fuzzy, 0 oöversatta.
- **768 av 1 825 poster är radgranskade; 1 057 återstår.** Batch 019 granskade 40 kontextmedvetna poster: 13 befintliga översättningar rättades och 27 godkändes utan ändring. Totalt skiljer 367 svenska översättningar från live-PO; 2 fuzzy poster har lösts och inga nya översättningar behövdes.
- Validering: `msgfmt --check --check-format`, `msgcmp --use-fuzzy` och egen kontroll av platshållare, markup, URL:er, radbrytningar, acceleratorer och enumvärden godkända. `l10n-lint` för batch 016: 0 fel och 0 varningar; full fil: 0 fel och 1 dokumenterad varning om den officiella valutabenämningen “Sierra Leone, leone”. Batch 017 gav 0 lintfel/varningar och en informationsnot om längdförhållande för den kontextanpassade etiketten “Språkområdets teckenkodning: ”; batch 018 gav 0 fel/varningar/informationsnoter. Hunspell-SV:s träffar för teckenkodnings-ID:n och Gurmukhi dokumenteras i undantagslistan.
- Granskningsmanifestet har `msgctxt` per rad och innehåller 768 unika käll-/kontextposter. Ändringslistan matchar exakt 367 faktiska översättningsskillnader mot live-PO.
- GNOME-TM: 767 unika granskade käll-/målpar verifierade i `gnome:reviewed/goffice/master/po`; batch 019 lade till 40 modulposter. TMX: 328 800 enheter, 165 557 unika EN–SV-par, SHA-256 `16fde32f5f4c21ea283f141e18bd343dbc408f1ce695f5b05a9e920c3732e6d6`. Pushad direkt till `main`, commit `b2565194adac949d74e1ee4f318716c88be913a5`; fjärrref verifierad. Inget är uppladdat till Damned Lies.
- Filer: [original](goffice.master.sv.original-2026-12-07.po), [granskad fil](goffice.master.sv.reviewed-2026-12-08.po), [diff](goffice.master.sv.review-2026-12-08.diff), [ändringslista](changed-entries-2026-12-07.tsv), [kontextmedvetet granskningsmanifest](reviewed-entries-2026-12-07.tsv), [batch 019](batch-019-reviewed-2026-12-08.tsv), [batch 019-validering](batch-019-validation-2026-12-08.json), [batch 018](batch-018-reviewed-2026-12-08.tsv), [batch 018-validering](batch-018-validation-2026-12-08.json), [Hunspell-undantag](hunspell-sv-undantag-2026-12-07.md), [statistik](stats-2026-12-08.json).
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>. Den granskade filens metadata använder samma namn och adress.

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

## Batch 013 — 2026-12-08

40 poster om diagrammotorer, regressionskurvor, diagramguiden, datakurvornas fyllningslägen och serieindex radgranskades mot aktuell POT och GOffice-källkod. 29 befintliga översättningar rättades; 11 godkändes. Bland rättningarna finns tydligare diagrammotor-/diagramtypnamn, naturligare beskrivningar av ritytan och regressionslinjen samt korrekt svenska för dataserieindex och förklaringsrutan. `none`, `absolute` och `relative` behölls som oförändrade enumvärden. `msgfmt`, `msgcmp`, batchens `l10n-lint`, Hunspell-SV och skyddat-innehållskontroller passerar.

## Batch 014 — 2026-12-08

40 poster om kubisk splineinterpolering, dataserieetiketter, fyllning, förklaringsvisning och diagramteman radgranskades mot GOffice-källkoden. 16 befintliga översättningar rättades och 24 godkändes. Bland rättningarna finns svensk beskrivning av splinevillkoren, korrigerade etiketttexter och särskiljning mellan huvudrutnät och mindre rutnät. Formatvärdet `%.1f%%` bevarades exakt. `msgfmt`, `msgcmp`, batchens `l10n-lint`, Hunspell-SV och skyddat-innehållskontroller passerar.

## Batch 015 — 2026-12-08

40 poster om GOffice-teman, visning av trendlinjer, GogView och teckenkodningsgrupper radgranskades mot aktuell källkod. 10 befintliga översättningar rättades och 30 godkändes. Rättningar omfattar naturligare beskrivningar, temaetiketten Guppi, skiftlägesfrågan, storleksändring och kategorin Övriga. Gog-typer, NULL och teckenkodnings-ID:n bevarades exakt. `msgfmt`, `msgcmp`, batchens `l10n-lint`, Hunspell-SV och skyddat-innehållskontroller passerar.

## Batch 016 — 2026-12-08

40 poster med olika teckenkodningar radgranskades mot GOffice-källkoden och GNOME-TM. 9 översättningar rättades, bland annat ordställningen i namnen på förenklad och traditionell kinesiska samt Farsi → Persiska. Alla kodnings-ID:n lämnades exakt oförändrade. `msgfmt`, `msgcmp`, batchens `l10n-lint`, Hunspell-SV och skyddat-innehållskontroller passerar.

## Batch 017 — 2026-12-08

40 poster i teckenkodningsväljaren radgranskades mot POT och aktuell GOffice-källkod. Fem översättningar rättades: `Thai` → `Thailändska`, `User Defined` → `Användardefinierad`, TCVN-felskrivningen korrigerades, `Visual Hebrew` återgavs som `Hebreiska i visuell ordning`, och `Locale:` preciserades till `Språkområdets teckenkodning:`. 35 översättningar godkändes utan ändring. Kodnings-ID:n bevarades exakt. Batchens l10n-lint: 0 fel/varningar; en informationsnot om längdförhållande dokumenteras. Fullfilens msgfmt/msgcmp och l10n-lint passerar med en känd valutavarning. Hunspell-SV:s träffar är kodnings-ID:n och dokumenterade. GNOME-TM uppdaterades exakt till 687 unika par för 688 manifestposter och pushades till main som `744db818`. Inget har skickats till Damned Lies.

## Batch 018 — 2026-12-08

40 poster med färgpalettnamn och konverteringsriktning radgranskades mot POT och aktuell GOffice-källkod. Nio befintliga översättningar rättades: `skall` blev `ska`; `red-orange` blev `rödorange`; `very dark gray` blev `mycket mörkgrå`; dull-nyanserna ändrades från `blek` till `dov`; och bright-nyanserna skiljdes från light med `klar` respektive `ljus`. 31 poster godkändes utan ändring. Batchens l10n-lint: 0 fel/varningar. Fullfilens msgfmt/msgcmp godkändes; l10n-lint rapporterar 0 fel och den dokumenterade varningen om “Sierra Leone, leone”. Hunspell-SV:s fem unika träffar gäller färgsammansättningar och `iconv-test`; de är dokumenterade. GNOME-TM uppdaterades exakt till 727 unika par för 728 manifestposter och pushades till main som `5af5f7fe`. Inget har skickats till Damned Lies.

## Batch 019 — 2026-12-08

40 nya poster om färgval, kombinationsrutor, filväljare och typsnittsstilar radgranskades mot aktuell POT och källkod. 13 befintliga översättningar rättades, bland annat `purplish blue` → `blålila`, menyobjektet för att lösgöra menyer, fontvikterna `Regular`/`Book` → `Normal`, `Black` → `Extra fet` och `Book Oblique` → `Normal sned`; 27 översättningar godkändes. Batchens l10n-lint: 0 fel/varningar/informationsnoter; Hunspell-SV flaggade inga ord. `msgfmt --check --check-format`, `msgcmp --use-fuzzy` och skyddat-innehållskontroller passerar. GNOME-TM innehåller nu 767 unika käll-/målpar för 768 manifestposter; inga ändringar har skickats till Damned Lies.
