# GIMP Help — master — dialogs — svenska

## Aktuell status 2026-12-08: senaste POT färdiggranskad lokalt

- Dagens POT har 3 411 aktiva och 3 411 unika källposter; SHA-256 `a625e198f9c7229bc59991d849f77a4268b029a21de707e48c789d0c8459d76c`. Den aktuella PO-filen från Damned Lies visar 271/834/2 306 (översatta/fuzzy/oöversatta). Den granskade filen matchar POT och är **3 411/0/0**.
- 3 393 oförändrade källposter återanvändes från den tidigare radgranskningen. Endast 18 nya eller omformulerade källsträngar granskades på nytt: 16 översattes och två fuzzy-översättningar rättades. Fjorton äldre källposter har utgått. Ingen dubbelgranskning av de övriga raderna.
- Den fullständiga granskade katalogen jämfört med dagens nedladdade PO ändrar 3 165 poster: 2 306 tidigare tomma, 834 fuzzy och 25 översatta poster. Batch 236 dokumenterar källskillnaderna och valideringen.
- `msgcmp --use-fuzzy`, `msgfmt --check --check-format`, DocBook-XML och markup-/länk-/platshållarkontroller passerar. Batch-l10n-lint utan `--gtk`: 0 fel/0 varningar. Helkatalog-lint: 0 fel och fem dokumenterade befintliga varningar. Hunspell-SV-undantag finns i batchrapporten.
- Den äldre 3 407-postersversionen har en uppladdningsaktivitet från 2026-11-30. Dagens 3 411-postersversion är **klar lokalt men ännu inte uppladdad**. GNOME-TM:n har alla 3 411 par verifierade; 18 nya poster pushades till `swedish-tm/main` (commit `70b6e197`).
- Dagens original, granskad fil, diff, POT, aktivitetssida, upstream-XML, lintresultat och batchrapport finns i [`batch-236/`](batch-236/).

## Tidigare kataloggranskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/>.
- Ursprunglig lokal statistik vid granskningen 2026-11-23: 2 094 översatta, 148 fuzzy och 37 oöversatta poster.
- Katalogen fylldes lokalt mot en äldre POT under den tidigare granskningen. De äldre valideringsresultaten och terminologikorrigeringarna nedan gäller den körningen; katalogen genomgår nu ny radgranskning mot aktuell POT.
- Översättarmetadata: Daniel Nylander <gnome@danielnylander.se>.
- GNOME-inskick: inget.

## Riktad terminologikorrigering — 2026-11-26

Två befintliga poster använder nu **Fyll** som verktygsnamn och **fyllnadsverktyg** i löptext. Katalogens tidigare radgranskning och statistik ändras inte; ingen GNOME-inskickning har gjorts.
- Validering av termrättningen: `msgfmt --check --check-format` godkändes; l10n-lint rapporterade 0 fel och inga varningar i de ändrade posterna. Markup, platshållare, pluralformer och radbrytningar är oförändrade. Hunspell-SV markerade bara Wilber, GIMP-maskotens namn.

## Batch 168 — 2026-11-29

20 strängar i dialogerna för verktygsförinställningar radgranskades mot aktuell POT och upstream-källfilerna `tool-presets-dialog.xml` samt `tool-preset-editor.xml`. Två översättningar rättades: taggmeningen gjordes idiomatisk, och verktygsnamnet Läkningsverktyg skrevs som etablerat UI-namn utan felaktig bestämd form. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; en informationsnotis om att svensk meningsordföljd börjar med `Med` efter en källfras som börjar med `<guilabel>`. Markup/platshållare stämmer, `msgcmp` mot POT passerar. Hunspell-SV markerade `Mappinställningar`, korrekt sammansättning i länktext. Ingen GNOME-inskickning.

## Källfiler för aktuell granskning

- `gimp-help.master.dialogs.sv.original.po`: svensk fil hämtad från Damned Lies 2026-11-29 före lokala ändringar (271/834/2302).
- `gimp-help.master.dialogs.current.pot`: aktuell POT 2026-11-29.
- `gimp-help.master.dialogs.sv.reviewed.po`: lokal arbetskatalog mot aktuell POT (3407/0/0); radgranskning pågår.
- `gimp-help.master.dialogs.sv.review.diff`: unified diff mellan aktuell upstream-fil och lokal arbetskatalog.

## Batch 169 — 2026-11-29

20 strängar i verktygsförinställningsredigeraren och mall-dialogen radgranskades mot aktuell POT och upstream-källfiler. En befintlig etikett rättades till GIMP UI-termen `Verktygsförinställningsredigeringsmeny`. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-flaggan `Mappinställningar` och `flikmenyknappen` är dokumenterade giltiga sammansättningar. Ingen GNOME-inskickning.

## Batch 170 — 2026-11-29

20 strängar om taggning och symmetrimålning radgranskades mot aktuell POT, källfilerna `tagging.xml` och `symmetry-painting.xml`, samt aktuell GIMP UI-katalog. En befintlig översättning rättades så att verktygsnamnen `Färgspruta`, `Smeta` och `Skugga` följer gränssnittet. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-undantagen är dokumenterade. Ingen GNOME-inskickning.

## Batch 171 — 2026-11-29

20 strängar i symmetrimålningsdialogen radgranskades mot senaste POT, upstream-källan och GIMP:s svenska UI-katalog. Fem befintliga översättningar rättades: X/Y-streck-etiketter, koordinatetiketter och beskrivningen av intervall mellan penseldrag. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-undantagen dokumenteras i batchmappen. Ingen GNOME-inskickning.

## Batch 172 — 2026-11-29

20 strängar om XCF-sparning och samplingspunkter radgranskades mot senaste POT och aktuella källfiler. Fyra befintliga formuleringar rättades: en felaktig mening, rubrik, kodblandning och `reticle`-översättning. 0 nya översättningar. l10n-lint: 0 fel/1 varning för exakt menystig `Visa > Visa samplingspunkter`; markup/platshållare och `msgcmp` godkända. Hunspell-undantagen dokumenteras. Ingen GNOME-inskickning.

## Batch 173 — 2026-11-29

20 strängar om snabbmask och fönsterhantering radgranskades mot aktuell POT och källfilerna. Två befintliga översättningar rättades för att beskriva markeringens aktiva läge och innehållet i snabbmaskkanalen korrekt. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 174 — 2026-11-29

20 strängar i inställningarna för verktygslådan radgranskades mot senaste POT, upstream-källan och GIMP:s svenska UI. En befintlig formulering rättades så att instruktionen omfattar klick, drag och släpp. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-undantaget dokumenteras. Ingen GNOME-inskickning.

## Batch 175 — 2026-11-29

20 strängar om verktygsalternativ, teman och systemresurser radgranskades mot senaste POT, relevanta källfiler och GIMP:s svenska UI. Fem befintliga översättningar rättades för verktygsnamn, färgschemavariant, storleksnivå och resursbeskrivningar. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup/platshållare och `msgcmp` godkända. Hunspell-undantaget dokumenteras. Ingen GNOME-inskickning.

## Batch 176 — 2026-11-29

20 befintliga strängar om mallar och taggning radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. En befintlig formulering rättades så att det framgår att endast resurser med valda taggar visas. 0 nya översättningar. l10n-lint: 0 fel, 0 varningar och 1 informationsnotis om placeringen av `<keycombo>`; markup, entiteter, platshållare, radbrytningar och tangentsekvens stämmer. `msgcmp --use-fuzzy` och `msgfmt --check --check-format` passerar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 177 — 2026-11-29

20 befintliga strängar om spegelsymmetri och plattläggning radgranskades mot senaste POT, upstream-källfilen och GIMP:s svenska UI. Fem befintliga texter rättades för att följa UI-termerna `Spegel` och `Centrumsymmetri` samt för att precisera axelbeskrivningarna. 0 nya översättningar. l10n-lint: 0 fel, 0 varningar, 0 informationsnotiser; markup och platshållare, radbrytningar och tangentsekvenser stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; inga okända ord i Hunspell-SV. Ingen GNOME-inskickning.

## Batch 178 — 2026-11-29

20 befintliga strängar om spegelsymmetri och spardialogen radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. Tre befintliga formuleringar rättades, däribland standardfilnamnet till `Namnlös.xcf`. 0 nya översättningar. l10n-lint: 0 fel/0 varningar/0 info; formatmarkörer, markup, radbrytningar och tangentsekvenser stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 179 — 2026-11-29

20 befintliga strängar om färgvisning och snabbmask radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. En befintlig formulering rättades så att snabbmaskens överlägg beskrivs som en halvgenomskinlig röd ton. 0 nya översättningar. l10n-lint: 0 fel/0 varningar/1 info; markup, platshållare, tangentsekvenser och radbrytningar stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 180 — 2026-11-29

20 befintliga strängar om fönsterhantering och verktygslådeinställningar radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. Inga ändringar behövdes. l10n-lint: 0 fel/0 varningar/0 info; markup, platshållare och tangentsekvenser stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-termer dokumenterade. Ingen GNOME-inskickning.

## Batch 181 — 2026-11-29

20 befintliga strängar om verktygsalternativ radgranskades mot senaste POT, upstream-källfilen och GIMP:s svenska UI. En befintlig rubrik rättades till idiomatiska `delas mellan verktyg`. l10n-lint: 0 fel/0 varningar/0 info; markup, platshållare och radbrytningar stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell rapporterade inga okända ord. Ingen GNOME-inskickning.

## Batch 182 — 2026-11-29

20 befintliga strängar om systemresurser och experimentella inställningar radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. Fyra befintliga texter rättades för tydligare betydelse och grammatik. l10n-lint: 0 fel/0 varningar/0 info; markup, platshållare och radbrytningar stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 183 — 2026-11-29

20 befintliga strängar om experimentella funktioner och gränssnittsinställningar radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. Tre befintliga termer rättades så att de följer gränssnittet. l10n-lint: 0 fel/0 varningar/1 info; markup, platshållare, radbrytningar och tekniska entiteter stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 184 — 2026-11-29

20 befintliga strängar om gränssnitt och inmatningsenheter radgranskades mot senaste POT, upstream-källfilerna och GIMP:s svenska UI. Tre befintliga översättningar justerades för UI-konsistens och tydligare svenska. l10n-lint: 0 fel/0 varningar/0 info; markup, platshållare och tangentsekvenser stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantag dokumenterat. Ingen GNOME-inskickning.

## Batch 185 — 2026-11-29

20 befintliga strängar om inmatningsenheter radgranskades. Tre befintliga texter rättades för termkonsistens och idiomatisk svenska. 0 nya översättningar. l10n-lint: 0 fel/0 varningar; markup, platshållare, entiteter och radbrytningar stämmer. `msgcmp` och `msgfmt --check --check-format` passerar; Hunspell-undantaget `Wintab` dokumenterat. Ingen GNOME-inskickning.

## Batch 186 — 2026-11-29

20 befintliga palettsträngar radgranskades. Två texter rättades: `Import` i ett index och `dialogfönster` till `dialogruta`. 0 nya översättningar. l10n-lint: 0 fel/0 varningar/5 info om `<quote>`-markeringar; markup, entiteter och formatering godkända. `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-undantaget `quote` dokumenterat. Ingen GNOME-inskickning.

## Batch 187 — 2026-11-30

20 befintliga strängar om palettredigeraren och öppna bild radgranskades. Inga ändringar behövdes. l10n-lint: 0 fel/0 varningar/0 info; markup och platshållare kontrollerade. `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-rapporterade markeringar är DocBook-element och GIMP-länk-ID:n. Ingen GNOME-inskickning.

## Batch 188 — 2026-11-30

20 befintliga strängar om filväljaren, navigering, MyPaint-penslar och lagermasker radgranskades. Fem texter rättades för tydligare filväg, korrekt GIMP-term för skjutreglage, maskpluraler och grammatik. 0 nya översättningar. l10n-lint: 0 fel/0 varningar/0 info; formatjämförelser, `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 189 — 2026-11-30

20 befintliga strängar om lagergränssnittet radgranskades. Inga ändringar behövdes; UI-termerna stämmer med GIMP master. l10n-lint: 0 fel/0 varningar/0 info, markup och platshållare kontrollerade. `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 190 — 2026-11-30

20 befintliga lager- och tangentbordssträngar radgranskades. Inga ändringar behövdes; terminologin stämmer med GIMP master. l10n-lint: 0 fel/0 varningar/0 info, formatjämförelser godkända, `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 191 — 2026-11-30

20 befintliga strängar om tangentbordsgenvägar, JPEG 2000 och färgkartan radgranskades. Fyra färgkartsmenyer rättades för att matcha GIMP master. l10n-lint: 0 fel/0 varningar/0 info, formatjämförelser godkända, `msgcmp` och `msgfmt --check --check-format` passerar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.

## Batch 192 — 2026-11-30

20 strängar om PDF-/PostScript-import och bilddialogen granskades mot senaste POT och källfiler. 16 befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag för `PostScript` och dess sammansättningar dokumenterade. 2 764/3 172 poster radgranskade; 408 återstår. Ingen GNOME-inskickning.

## Batch 193 — 2026-11-30

20 strängar i bild- och histogramdialogerna granskades mot senaste POT och upstream-källor. Nio befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag dokumenterade. 2 784/3 172 poster radgranskade; 388 återstår. Ingen GNOME-inskickning.

## Batch 194 — 2026-11-30

20 strängar i histogram-, export- och gradientdialogerna radgranskades mot senaste POT och upstream-källor. Tio befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag för Exif och XMP dokumenterade. 2 804/3 172 poster radgranskade; 368 återstår. Ingen GNOME-inskickning.

## Batch 195 — 2026-11-30

20 katalogposter granskades (19 översättningsbara textposter och en oförändrad CSS-kodsträng). Inga fel hittades; 0 ändringar. Batchens l10n-lint har 0 fel, 1 dokumenterad varning om procenttecken i kod och 2 informationsnotiser. Full katalog: 0 fel och 7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och egen markup-/platshållarkontroll passerar. Hunspell-undantag dokumenterade. 2 824/3 172 poster radgranskade; 348 återstår. Ingen GNOME-inskickning.

## Batch 196 — 2026-11-30

20 XPM, XMC, XBM, WebP och TIM-strängar granskades mot senaste POT och upstream-master. Alla befintliga översättningar är korrekta; 0 ändringar. Batch-l10n-lint, `msgcmp`, `msgfmt --check --check-format` och markup-/radbrytningskontroller passerar. Full katalog har 0 lintfel och 7 tidigare dokumenterade varningar. Hunspell-undantag dokumenterade. 2 381/3 170 unika texter radgranskade; 789 återstår vid slutet av batch 196. Ingen inskickning.

## Batch 197 — 2026-11-30

20 koordinat-, TIFF- och TGA-strängar granskades mot senaste POT och upstream-källor. En befintlig mening rättades för idiomatik; 0 nya översättningar. Batch-l10n-lint, `msgcmp`, `msgfmt --check --check-format` och markup-/radbrytningskontroller passerar. Full katalog: 0 lintfel och 7 tidigare dokumenterade varningar. Hunspell-undantag dokumenterade. 2 421/3 170 unika texter granskade; 709 återstår enligt coverage-audit 2026-11-30. Ingen inskickning.


## Korrigerad täckningsräkning — 2026-11-30

Coverage räknas från unika `msgid` i senaste POT, med granskade nycklar hämtade ur 160 individuella batchkataloger. Dubbletter mellan batchar räknas en gång. Bildmetadata (`@@image:`) och de två `no-wrap`-poster som är kod/identifierare ingår inte i översättningsbara strängar. Resultat: 2 601 av 3 170 radgranskade; 569 återstår. Bevis: `coverage-audit-2026-11-30.json` och `unreviewed-keys-2026-11-30.json`.


## Batch 198 — 2026-11-30

20 ogranskade fuzzy-strängar för SVG, Sun Raster, SGI, RGBE, råbild, QOI och Photoshop granskades mot aktuell upstream-källa. Alla svenska formuleringar var korrekta; 20 fuzzy-statusar verifierades och löstes lokalt, 0 textändringar. Batch-l10n-lint 0 fel/0 varningar; `msgcmp`, `msgfmt` och formatkontroller passerar. 2 421/3 170 unika översättningsbara texter granskade; 709 återstår. Ingen GNOME-inskickning.


## Batch 199 — 2026-11-30

20 fuzzy-strängar i PSD-, PostScript-, PNM- och PNG-export granskades mot aktuella upstream-källor. En befintlig formulering förtydligades om dialogrutan Bildegenskaper; inga nya översättningar. 20 fuzzy-statusar verifierades och löstes lokalt. Batch-l10n-lint 0 fel/0 varningar; `msgcmp`, `msgfmt` och markupkontroller passerar. 2 441/3 170 unika texter granskade; 709 återstår. Ingen GNOME-inskickning.


## Batch 200 — 2026-11-30

20 fuzzy-strängar för Alias Pix, PFM, PDF, PCX, GIMP-mönster, OpenRaster, MNG och JPEG XL granskades mot aktuell upstream. Alla svenska formuleringar är korrekta; 20 fuzzy-statusar löstes lokalt, 0 textändringar. Batch-l10n-lint 0 fel/0 varningar; `msgcmp`, `msgfmt` och markupkontroller passerar. 2 461/3 170 unika texter granskade; 709 återstår. Ingen inskickning.


## Batch 207 — 2026-11-30

20 oöversatta rader fylldes efter radgranskning mot senaste POT och GNOME-källkod. En tidigare granskad procentsats ändrades till `5–10 procent` och en felaktig `python-format`-flagga togs bort. Sex lokala utkast förfinades, varav den äldre översättningsrättelsen redovisas separat. Batch-l10n-lint: 0 fel/0 varningar; full katalog: 0 fel/7 varningar, samma som baslinjen. `msgcmp`, `msgfmt --check --check-format` och formatkontroller passerar. Hunspell-undantag finns i batchrapporten. Täckning: 2 601/3 170 unika strängar; 569 återstår. Ingen GNOME-inskickning.


## Batch 208 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och källkod på commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Upstream före ändring: 271 översatta, 834 fuzzy, 2 302 oöversatta av 3 407. Lokal komplett arbetsfil efter granskning: 3 407 översatta, 0 fuzzy, 0 oöversatta.

20 strängar granskades: 17 nya översättningar och 3 befintliga fuzzy-översättningar rättades och avfuzzades. Unik täckning ökade till 2 621/3 170; 549 strängar återstår. GNOME-TM: 5 par tillagda, 5 befintliga poster uppdaterade och 10 redan identiska.

Validering: batchens l10n-lint 0 fel/0 varningar/2 informationsnotiser; full katalog 0 fel/7 varningar (samma sju som baslinjen). `msgcmp` och `msgfmt --check --check-format` passerar. DocBook-markup, länkmål, platshållare, URL:er och radbrytningar matchar. Hunspell-SV-undantagen `A8`, `ABGR8`, `AEXP`, `ANSI-escape-sekvenser`, `ASCII-konst`, `ritytan`, `ritytan.` och `ritytor` dokumenteras i batchmappen. Ingen GNOME-inskickning.


## Batch 209 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Upstream före ändring: 271 översatta, 834 fuzzy, 2 302 oöversatta av 3 407. Lokal arbetsfil efter granskningen: 3 407/0/0.

20 strängar granskades: 13 nya översättningar; 3 fuzzy-rader granskades och avfuzzades. Två fuzzy-texter rättades, en var redan korrekt. Fyra redan översatta rader verifierades utan ändring. Katalogtäckning: 2 641/3 170; 529 återstår.

Validering: batchens l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar (samma sju som batch 208). `msgcmp` och `msgfmt --check --check-format` passerar. DocBook-markup, platshållare, länkar, URL:er och radbrytningar matchar. Hunspell-SV-undantagen dokumenteras i batchmappen. GNOME-TM innehåller samtliga 20 granskade rader. Ingen GNOME-inskickning.


## Batch 210 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och upstream-källor från `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändring: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal fullkatalog 3 407/0/0.

20 rader granskades: 12 nya översättningar, 4 fuzzy-poster rättade och avfuzzade, 4 redan översatta rader verifierade. Täckning: 2 661/3 170; 509 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma sju som batch 209. `msgcmp`, `msgfmt --check --check-format`, markup-, platshållar-, länk-, URL- och radbrytningskontroller godkända. Hunspell-SV-undantag redovisas i batchmappen. GNOME-inskickning har inte gjorts.




## Batch 211 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 8 nya översättningar, 4 fuzzy-rader rättade och avfuzzade, 1 befintlig felöversättning rättad, 7 befintliga översättningar verifierade. Täckning: 2 681/3 170; 489 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma baslinje som batch 210. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar och kontrollerades manuellt. Ingen GNOME-inskickning.



## Batch 212 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 10 nya översättningar, 4 fuzzy-rader rättade och avfuzzade, 3 korrekta fuzzy-texter avfuzzade, 1 befintlig felöversättning rättad, 2 befintliga översättningar verifierade. Täckning: 2 701/3 170; 469 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma baslinje som batch 211. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; importen lade till 2 poster, uppdaterade 6 och fann 12 redan matchande. Ingen GNOME-inskickning.




## Batch 213 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 5 nya översättningar och 7 fuzzy-rader rättade och avfuzzade. 8 övriga rader verifierades. Täckning: 2 721/3 170; 449 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma baslinje som batch 212. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; importen lade till 2 poster, uppdaterade 7 och fann 11 redan matchande. Ingen GNOME-inskickning.




## Batch 214 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 5 nya översättningar och 12 fuzzy-rader rättade och avfuzzade. Två befintliga stavfel rättades och en korrekt rad verifierades. Täckning: 2 741/3 170; 429 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma baslinje som batch 213. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; importen lade till 3 poster, uppdaterade 7 och fann 10 redan matchande. Ingen GNOME-inskickning.




## Batch 215 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 15 nya översättningar och 5 fuzzy-rader rättade och avfuzzade. Täckning: 2 761/3 170; 409 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma baslinje som batch 213. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen lade till 7 poster, uppdaterade 8 och fann 5 redan matchande. Ingen GNOME-inskickning.




## Batch 216 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 5 nya översättningar och 14 fuzzy-rader rättade och avfuzzade; 1 korrekt befintlig text behölls. Täckning: 2 761/3 170; 389 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, en färre än batch 215. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen lade till 8 poster och uppdaterade 12. Ingen GNOME-inskickning.




## Batch 217 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 19 nya översättningar lades till; en korrekt befintlig översättning behölls. Täckning: 2 801/3 170; 369 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, en färre än batch 215. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen lade till 4 poster, uppdaterade 18 och fann 2 redan matchande. Ingen GNOME-inskickning.




## Batch 218 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 17 nya översättningar lades till; 3 korrekta befintliga översättningar behölls. Täckning: 2 801/3 170; 349 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, en färre än batch 215. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; batchimporten lade till 11 poster, uppdaterade 2 äldre poster och fann 7 matchande. Ingen GNOME-inskickning.



## Batch 219 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 15 tomma strängar översattes; 3 fuzzy-poster korrigerades och avfuzzades; 2 korrekta befintliga översättningar behölls. Totalt ändrades 18 PO-poster, där en äldre TM-formulering ersattes. Täckning: 2 841/3 170; 329 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, samma antal som batch 218. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; alla 20 batchposter matchar TM efter importen; den gamla generella magentaposten ersattes. Ingen GNOME-inskickning.



## Batch 220 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 14 tomma strängar översattes; 5 fuzzy-poster avfuzzades, varav 2 översättningar korrigerades; 1 korrekt befintlig översättning behölls. Totalt ändrades 19 PO-poster. Terminologin för “Color tag” uppdaterades till “färgtagg”. Täckning: 2 861/3 170; 309 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, samma antal som batch 219. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen uppdaterade den generella Color tag-posten; 19 batchposter matchade redan. Ingen GNOME-inskickning.



## Batch 221 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 13 tomma strängar översattes; 6 fuzzy-översättningar korrigerades och avfuzzades; 1 korrekt befintlig översättning behölls. Totalt ändrades 19 PO-poster. “Paste Named” fick samma böjning som GIMP-gränssnittets “Klistra in namngiven”. Täckning: 2 881/3 170; 289 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, samma antal som batch 220. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen korrigerade fyra äldre generiska och dialogspecifika Paste Named-varianter; 18 batchposter matchade redan. Ingen GNOME-inskickning.


## Batch 222 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (b0815a6c…), svensk PO och källkod i GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar POT med 3 407/0/0.

20 unika kösträngar granskades; inga nya översättningar behövdes. Två kösträngar rättades. Två tidigare granskade strängar rättades retroaktivt och en hänvisning i löptext synkades. Totalt 4 befintliga översättningar ändrades. Täckning: **2 901/3 170**, 269 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-SV-undantag dokumenterade. 20/20 exakta källträffar i GNOME-TM; TMX parsades. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 223 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (b0815a6c…), aktuell svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika kösträngar granskades. Alla befintliga svenska översättningar bedömdes korrekta; inga ändringar eller nya översättningar behövdes. 20/20 källsträngar matchade GNOME-TM. Täckning: **2 921/3 170**, 249 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantaget Skurlängdskodad är dokumenterat. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 224 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (b0815a6c…), aktuell svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika kösträngar granskades. En befintlig översättning rättades: formuleringen om C-exportens kommentarskryssruta gjordes entydig. Inga nya översättningar. Täckning: **2 941/3 170**, 229 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchade TM efter att den rättade posten uppdaterats. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 225 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (b0815a6c…), svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika strängar granskades. En bildtext ändrades från ”som lista” till etablerat ”listvy”, i linje med ”rutnätsvy”. Inga nya översättningar. Täckning: **2 961/3 170**, 209 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchade GNOME-TM efter TM-uppdatering. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.





## Batch 226 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`), svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika strängar granskades. 14 oöversatta strängar fylldes i. Fem fuzzy-poster avfuzzades; fyra befintliga översättningar rättades och en bekräftades. Täckning: **2 981/3 170**, 189 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp`, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchar den uppdaterade GNOME-TM:n. `msgfmt --check` körs när hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 227 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`), svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika strängar granskades. 19 oöversatta strängar fylldes i. En befintlig översättning ändrades från ”slingor” till den etablerade GIMP-termen ”banor”. Ingen fuzzy-post fanns. Täckning: **3 001/3 170**, 169 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp`, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchar den uppdaterade GNOME-TM:n. `msgfmt --check` körs när hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 228 — 2026-11-30

GNOME-katalog: [https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`), svensk PO och GNOME/gimp-help master (f9e0d91edf99c901a6e61ca793f6c9216cd38fc3). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika strängar granskades. 19 oöversatta strängar fylldes i. En befintlig formulering ändrades till ”Med den här knappen kan du”. Ingen fuzzy-post fanns. Täckning: **3 021/3 170**, 149 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp`, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchar den uppdaterade GNOME-TM:n. `msgfmt --check` körs när hela modulen är granskad. Ingen GNOME-inskickning.


## Batch 234 — 2026-11-30

12 tidigare ogranskade unika strängar radgranskades mot senaste POT och upstream-källor. Fem befintliga översättningar rättades: två i de nygranskade källsträngarna och tre terminologikorrigeringar. Tio ytterligare översättningar verifierades utan ändring. Termerna Run-Length Encoding/Encoded följer nu konsekvent **körlängdskodning/körlängdskodad**. Täckning: **3 045/3 170**, 45 återstår; den separata batchkön har 45 nycklar. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 tidigare varningar. `msgcmp` mot aktuell POT godkänt; `msgfmt --check` väntar tills hela modulen är klar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.
