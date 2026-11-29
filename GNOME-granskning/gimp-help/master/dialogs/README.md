# GIMP Help — dialogs (pågående)

- **Aktivitet:** https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/
- **Gren:** `master`
- **Senaste POT:** hämtad och kontrollerad 2026-11-29; 3 407 aktiva poster; SHA-256 `c5aec982c9e18537036ffab48274bd10e8991e844cda46c00e298bf506665d71`
- **Damned Lies före arbetet:** 271 översatta, 834 fuzzy, 2 302 oöversatta (verifierat 2026-11-29)
- **Lokal arbetskopia efter batch 135:** 2 721 översatta, 411 fuzzy och 275 tomma poster; 213 synliga strängar och 62 källmarkerade `@@image`-metadata återstår.
- **Radgranskat hittills:** 2 451 ändrade poster i 135 batcher; 2 027 nya översättningar och 402 rättade befintliga översättningar. 423 fuzzy-poster har fått sin fuzzy-markering borttagen efter granskning.

Original aktuell PO, POT, aktivitetssida, granskad PO och unified diff finns i denna katalog. Arbetsfilen är `gimp-help.master.dialogs.sv.working-2026-11-29.po`; detaljer per batch finns i arkivet `reviews/gnome-progress/`.

Batch 1 omfattade välkomstdialogen, symmetrimålning, sparadialogen och `%x`-variabeln. Batch 2 omfattade välkomstdialogen, ångringshistorik och verktygsförinställningar. Batch 3 omfattade verktygsförinställningsredigeraren och mallar. Batch 4 omfattade mallar, taggning och symmetrimålning. Batch 5 fortsatte med symmetrimålningens axlar och transformering. Batch 6 omfattade plattläggning, mandala, spara/exportera och samplingspunkter. Batch 7 fortsatte med samplingspunkternas färgvärden och färgmodeller. Batch 8 granskade hela avsnittet om snabbmasker och rättade den gemensamma rubriken “Activating the Dialog”. Batch 9 granskade 28 poster om fönsterhantering, fokus och fönsterpositioner. Batch 10 granskade 22 poster om verktygslådans utseende, färgområden och verktygsgrupper. Batch 11 granskade ytterligare fuzzy-poster om verktygsgrupper. Batch 12 rättade 39 fuzzy-översättningar om ångringshistorik, verktygsförinställningar, mallar, symmetrimålning, spara bild och samplingspunkter. Batch 13 fyllde 25 tomma poster och rättade två fuzzy-etiketter i temainställningar och systemresurser. Batch 14 fyllde sju strängar om nätverksåtkomst och miniatyrbilder. Batch 15 fyllde två strängar om kanalvärden och HTML-notation. Batch 16 fyllde 13 strängar om experimentell lekplats och verktyg samt rättade tre fuzzy-översättningar. Batch 17 fyllde 25 texter om språk- och förhandsvisningsinställningar, sökning, kortkommandon och pekarinställningar. Batch 18 fyllde 25 texter om penselkonturer, pekare, inmatningsenheter och inmatningskontroller. Batch 19 fyllde 26 texter om inmatningskontroller, mushjulshändelser samt bildimport och -export. Batch 20 fyllde 26 texter om färgprofiler, metadata och exportinställningar. Batch 21 fyllde 25 texter om exportformat, fönsterbeteende, zoomning samt namn- och statusrader. Batch 22 fyllde 24 texter om formatvariabler och bildfönstrets utseende; fyra kodvariabler bevarades exakt. Batch 23 fyllde 26 texter om utfyllnad, ikonteman, hjälpsystemet och mappar. Batch 24 översatte åtta texter om resurssökvägar och visningsinställningar. Batch 25 översatte åtta texter om resursmappar och visningsrutnät. Batch 26 översatte 13 texter om skärmkalibrering och standardbildinställningar. Batch 27 översatte 19 texter om visningsinställningar och felsökning. Batch 28 översatte 16 texter om GIMP:s färghantering. Batch 29 översatte 12 texter om återgivningsmetoder och korrekturgranskning. Batch 30 översatte 13 texter om färgrymder och profilpolicyer. Batch 31 översatte 16 texter om ritytans interaktion och fästning. Batch 32 översatte nio texter om fästavstånd och modifierartangenter. Batch 33 översatte 15 texter i pekardialogen. Batch 34 översatte 14 texter om mönsterdialogrutan. Batch 35 översatte 13 texter om mönsterlistan och filhantering. Granskade poster förs löpande in i `swedish-tm`.

- `l10n-lint`: 0 fel, 146 befintliga varningar när tomma och fuzzy poster undantas. Batch 8, 9, 10 och 11 kontrollerades separat mot motsvarande POT-utdrag: 0 fel och 0 varningar. Batch 12 gav 0 fel och 1 varning (`duplicate-words`) för den exakta UI-stigen Visa > Visa samplingspunkter; den upprepade menyrubriken är nödvändig. Batch 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 och 23: 0 fel och 0 varningar; batch 17 har en informativ gränsnotering när översättningen inleds med löptext efter en källtagg. Övriga varningar gäller katalogens befintliga DocBook-/interpunktionstillstånd och ett skyddat kortkommando.
- DocBook-taggar, skyddade attribut och formatplatshållare jämfördes i batcherna utan avvikelser.
- `hunspell -d sv_SE`: batch 8 flaggade `snabbmask` med böjningar, `markeringsmask` med böjningar och `8-bitarskanal`; detta är korrekta GIMP-termer och sammansättningar, dokumenterade i `hunspell-undantag-batch-08.md`. Batch 9 flaggade `namnlist` och böjningar, en etablerad term i GNOME TM dokumenterad i `hunspell-undantag-batch-09.md`. Batch 10 flaggade `förgrunds-` i samordnad svensk sammansättning och `långklicka`, en korrekt GIMP-gestterm; båda dokumenteras i `hunspell-undantag-batch-10.md`. Batch 11 gav inga stavningsanmärkningar efter att DocBook-taggar och attribut tagits bort. Batch 12 flaggade Ikontema, dockningsbar och flikmenyknappen; samtliga är korrekta sammansättningar som dokumenteras i `hunspell-undantag-batch-12.md`. Batch 13 flaggade GEGL och ikonstorlekar; båda undantagen är dokumenterade i `hunspell-undantag-batch-13.md`. Batch 14 gav inga Hunspell-anmärkningar. Batch 15 flaggade endast den oförändrade UI-etiketten `Hex`, dokumenterad i `hunspell-undantag-batch-15.md`. Batch 16 flaggade `--show-playground`, `OpenCL`, `Computing`, `Language` och `N-punktsdeformeringsverktyg`; de tekniska namnen och GIMP-termen dokumenteras i `hunspell-undantag-batch-16.md`. Batch 17 flaggade `PCRE-syntaxen`, en korrekt böjning av en teknisk term som dokumenteras i `hunspell-undantag-batch-17.md`. Batch 18 flaggade `Wintab`, produkt- och API-namnet som dokumenteras i `hunspell-undantag-batch-18.md`. Batch 19-undantagen `-export`, `huvudmusens`, `modifierartangenter` och `stdout` är dokumenterade i `hunspell-undantag-batch-19.md`. Batch 20-undantagen för EXIF/IPTC/XMP och rotationsmetadata finns i `hunspell-undantag-batch-20.md`. Batch 21-undantagen för Darktable, RawTherapee, RAW-bildformat och GIMP:s namnlist finns i `hunspell-undantag-batch-21.md`. Batch 22 dokumenterar `px` som standardförkortning för bildpunkter; formatkoderna `%o`, `%X`, `%y` och `%Y` bevaras exakt. Batch 23 dokumenterar `docs.gimp.org`, `ikontema`, `rityta` och `tmp` i `hunspell-undantag-batch-23.md`. Batch 24 gav inga Hunspell-anmärkningar. Batch 25 gav inga anmärkningar efter terminologijustering. Batch 26 gav inga Hunspell-anmärkningar. Batch 27 flaggade `snabbmask`, `gdb` och `lldb`; undantagen är dokumenterade i `hunspell-undantag-batch-27.md`. Batch 28 flaggade `.icc` och `manufacturer` i oförändrad sökväg; dokumenterat i `hunspell-undantag-batch-28.md`. Batch 29 gav inga Hunspell-anmärkningar. Batch 30 flaggade tekniska profilnamn och `European Color Initiative`; dokumenterat i `hunspell-undantag-batch-30.md`. Batch 31 flaggade etablerad GIMP-term `rityta`; dokumenterat i `hunspell-undantag-batch-31.md`. Batch 32:s terminologiundantag finns i `hunspell-undantag-batch-32.md`. Batch 33 dokumenterar `rityta`, `Hex`, `HSV` och `CMYK`. Batch 34 gav inga Hunspell-anmärkningar. Batch 35 flaggade `patterns`, `.pat` och `root`, dokumenterat i `hunspell-undantag-batch-35.md`. Batch 36 dokumenterar `flerfönsterläget` som termundantag. Batch 37 gav inga Hunspell-anmärkningar. Batch 38 dokumenterar `modifierartangenter` som terminologiundantag. Batch 39 gav inga Hunspell-anmärkningar. Batch 40 dokumenterar `markeringsmask` som GIMP-termundantag. Batch 41 dokumenterar SVG-termer som Hunspell-undantag. Tidigare batchers undantag finns i respektive notering.
- Kör `msgfmt --check` först när hela katalogen är klar.
- Inget har skickats till GNOME.
 Batch 42 fyllde 15 strängar om palettvyn, palettredigeraren och paletthantering. Batchens l10n-lint gav 0 fel och 0 varningar. Hunspell-undantagen `förgrunds-` och `palettes` är dokumenterade.
 Batch 43 fyllde 18 strängar om palettimport, provtagning och palettformat. Batchens l10n-lint gav 0 fel och 0 varningar. Undantag för officiella formatnamn dokumenteras.
 Batch 44 fyllde 14 strängar om palettkolumner, paletthantering, export och förskjutning. l10n-lint gav 0 fel och 0 varningar.
 Batch 45 fyllde åtta strängar om palettgradienter och sortering. l10n-lint gav 0 fel och 0 varningar.
 Batch 46 fyllde 16 strängar om palettsortering och dess syntax. l10n-lint gav 0 fel och 0 varningar; skivuttryckens exempel jämfördes tecken för tecken.
 Batch 47 fyllde sju strängar om palettredigeraren och rättade en oidiomatisk fras i TM. l10n-lint gav 0 fel och 0 varningar; Hunspell-undantag är dokumenterade.
 Batch 48 fyllde 15 strängar om palettredigerarens meny och knappar. Tre oidiomatiska eller felaktiga termer i TM rättades. l10n-lint gav 0 fel och 0 varningar; Hunspell gav inga anmärkningar.
 Batch 49 fyllde 14 strängar om filväljaren, mappar och bokmärken. l10n-lint gav 0 fel och 0 varningar; Hunspell gav inga anmärkningar.
 Batch 50 fyllde 16 strängar om filväljarens navigering, sortering och snabbmeny. l10n-lint gav 0 fel och 0 varningar; Hunspell gav inga anmärkningar.
 Batch 51 fyllde 18 strängar om filtypsfilter, förhandsvisning, bokmärken och sökning. l10n-lint gav 0 fel och 0 varningar; Hunspell-undantaget PSD-fil är dokumenterat.
 Batch 52 fyllde sex strängar om filsökning och inbäddade arbetsfärgrymder. l10n-lint gav 0 fel och 0 varningar; tekniska Hunspell-undantag är dokumenterade.

Batch 53 fyllde 15 strängar om navigeringsdialogen, zoomreglage och bildfönstrets storlek. `l10n-lint` gav 0 fel och 0 varningar; markup, platshållare och kortkommandon stämmer. Hunspell gav inga anmärkningar. Ingen GNOME-inskickning.

Batch 54 fyllde två strängar och rättade 13 felaktiga fuzzy-översättningar i avsnittet om MyPaint-penslar. `l10n-lint` gav 0 fel och 0 varningar; markup och platshållare stämmer. Hunspell-undantag för produktnamn och svenska sammansättningar är dokumenterade. Ingen GNOME-inskickning.

Batch 55 fyllde 16 strängar och rättade fyra fuzzy-översättningar om MyPaint-penslarnas vyer och snabbmeny. TM-raden för penselval beroende på inställningarna rättades. `l10n-lint` gav 0 fel och 0 varningar; markup och platshållare stämmer. Hunspell-undantag för produktnamn och sammansättningar dokumenteras. Ingen GNOME-inskickning.

Batch 56 fyllde 13 strängar och rättade två felaktiga fuzzy-översättningar om lagermasker. `l10n-lint` gav 0 fel och 0 varningar; format, markup och kortkommandon stämmer. Hunspell-undantag för GIMP-termer dokumenteras. Ingen GNOME-inskickning.

Batch 57 fyllde 11 strängar och rättade fem felaktiga fuzzy-översättningar om lagermasksexemplet och lagerdialogen. `l10n-lint` gav 0 fel och 0 varningar; format och markup stämmer. Hunspell-undantag dokumenteras. Ingen GNOME-inskickning.

Batch 58 fyllde 14 strängar och rättade fyra fuzzy-översättningar om lagerlistans sökning, synlighet och låsinställningar. `l10n-lint` gav 0 fel och 0 varningar; format, markup och kortkommandon stämmer. Hunspell-undantag dokumenteras. Ingen GNOME-inskickning.

Batch 59 fyllde 14 strängar och rättade nio felaktiga fuzzy-översättningar om låsta alfakanaler och lagereffekter. `l10n-lint` gav 0 fel och 0 varningar; markup och länkar stämmer. Hunspell-undantag för GEGL dokumenteras. Ingen GNOME-inskickning.

Batch 60 fyllde 15 strängar och rättade fem fuzzy-översättningar om lagerlistan, miniatyrbilder och lageregenskaper. `l10n-lint` gav 0 fel och 0 varningar; format, länkar och kortkommandon stämmer. Hunspell gav inga anmärkningar. Ingen GNOME-inskickning.

Batch 61 fyllde 16 strängar och rättade sex felaktiga fuzzy-översättningar om lageråtgärder, dra och släpp samt snabbmenyn. `l10n-lint` gav 0 fel och 0 varningar; format, markup och kortkommandon stämmer. Hunspell gav inga anmärkningar. Ingen GNOME-inskickning.

Batch 62 fyllde 23 strängar om lagerdialogens menyer, länkade bilder och lageregenskaper. `l10n-lint` gav 0 fel och 0 varningar; taggar och länkar matchar källan. Hunspell flaggade `ritytan`, `text-`, `.XCF-bilden` och `Toningsrymd`. `ritytan` och `Toningsrymd` är etablerade GIMP-termer; `text-` är en korrekt samordnad sammansättning i ”text- eller vektoregenskaper” och `.XCF-bilden` bevarar filändelsen. Batch 62 är inte inskickad till GNOME.

Batch 63 fyllde sju strängar om dialogrutan för kortkommandon. `l10n-lint` gav 0 fel och 0 varningar; markup, platshållare och `<keycap>` kontrollerades. Hunspell gav inga anmärkningar. Ingen GNOME-inskickning.

Batch 64 fyllde elva strängar om rastrering, lagerstorlek och lagersammanfogning. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och länkar stämmer. Hunspell-undantag för `rasterlager`, `text-` och `vektor-` finns dokumenterade. Ingen GNOME-inskickning.

Batch 65 fyllde tolv strängar om dialogrutan för kortkommandon. `l10n-lint` gav 0 fel och 0 varningar; DocBook-markup och tangenttaggar matchar. Hunspell flaggade endast tangentnamnet `Esc`, som dokumenterats som undantag. Ingen GNOME-inskickning.

Batch 66 fyllde 21 strängar om JPEG 2000-komprimering och profiler. `l10n-lint` gav 0 fel och 0 varningar; formatkontrollen godkändes. Hunspell-undantag för kodström, JPEG 2000-koder och profilnamn dokumenteras. Ingen GNOME-inskickning.

Batch 66 fyllde 21 strängar om JPEG 2000-komprimering och profiler. `l10n-lint` gav 0 fel och 0 varningar; formatkontrollen godkändes. Hunspell-undantag för kodström, JPEG 2000-koder och profilnamn dokumenteras. Ingen GNOME-inskickning.

Batch 67 fyllde 21 strängar om färgkartor och indexerade bilder. `l10n-lint` gav 0 fel och 0 varningar; DocBook-markup och tangentkombinationer bevarades. Hunspell-undantag för Ctrl-klick, GIMP-genitiv och färgkartspost dokumenteras. Ingen GNOME-inskickning.

Batch 68 fyllde 17 strängar om färgkartans knappar, snabbmeny och markering. Rättade en felaktig TM-träff som angav förgrundsfärg i stället för bakgrundsfärg. `l10n-lint` gav 0 fel och 0 varningar; keycap-taggar bevarades. Hunspell-undantag för Ctrl/Skift-klick dokumenteras. Ingen GNOME-inskickning.

Batch 69 fyllde 14 strängar om PDF-import. `l10n-lint` rapporterade 0 fel och en varning för bindestrecket i det bokstavliga exemplet `<userinput>4-7,9</userinput>`; exemplet måste bevaras exakt. Övriga formatkontroller godkändes. Hunspell-undantag för `.pdf` och XCF dokumenteras. Ingen GNOME-inskickning.

Batch 70 fyllde nio strängar om PostScript-import. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och formatnamn stämmer. Hunspell-undantag för PostScript-termer, filändelser och tekniska sammansättningar dokumenteras. Ingen GNOME-inskickning.

Batch 71 fyllde elva strängar om bildlistan och dess vyer. `l10n-lint` gav 0 fel och 0 varningar; taggar och markup stämmer. TM-termen `displayer` rättades till `vyer`. Hunspell-undantag för GIMP-funktionsnamn och facktermer dokumenteras. Ingen GNOME-inskickning.

Batch 72 fyllde 19 strängar om histogram och färgkanaler. `l10n-lint` samt kontroller av DocBook-taggar, kod och platshållare godkändes utan avvikelser. Hunspell-undantag för `Histogramdialogrutan`, `histogrambaserad` och `TRC` dokumenteras. Den aktuella POT-filen är oförändrad; vid arbete efter batch 72 återstod 1 085 synliga oöversatta strängar. Ingen GNOME-inskickning. Fullständig `msgfmt --check` körs när hela komponentfilen är klar.

Batch 73 fyllde 16 strängar om histogrammets intervall och statistik. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och etiketter kontrollerades. Hunspell flaggade endast den korrekt sammansatta termen `Histogramdialogrutan`, dokumenterad i batch 72. 1 069 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 74 fyllde 17 strängar om HEIF-, AVIF-, WebP- och JPEG XL-export. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och formatnamn bevarades. Hunspell-undantag för codec-format, metadata och färgunderprovtagning dokumenteras. 1 052 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 75 fyllde tolv strängar om Gradientredigeraren, dess aktivering och förhandsvisning. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och tangenttaggen `<keycap>Ctrl</keycap>` stämmer. Hunspell-undantag för GIMP-termer och färgmodellen HSV dokumenteras. 1 040 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 76 fyllde nio strängar om gradientreglage, segmentmarkering och förhandsvisning. `l10n-lint` gav 0 fel och 0 varningar; DocBook-taggar och båda Skift-tangenttaggarna stämmer. Hunspell flaggade endast ändelserna `-klicka` och `-klickar` efter tangenttaggen; de bildar de korrekta uttrycken Skift-klicka och Skift-klickar. 1 031 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 77 fyllde tolv strängar om snabbmenyn och färger för gradientändpunkter. `l10n-lint` gav 0 fel och 0 varningar; markup, menyetiketter och hakparenteser bevarades. Hunspell flaggade endast sammansättningarna `Gradientredigeraren` och `Gradientredigerarens`, som är etablerade GIMP-termer. 1 019 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 78 fyllde 16 strängar om att hämta och spara gradientändpunkters färger. `l10n-lint` gav 0 fel och 0 varningar; markup, palettreferens och hakparenteser stämmer. Hunspell flaggade `FG/BG-färg`, `FG` och `RGBA-platser`, korrekta UI- och färgformatbeteckningar. 1 003 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 79 fyllde 18 strängar om gradientens blandnings- och färgsättningsfunktioner. `l10n-lint` gav 0 fel och 0 varningar; formatkontrollen godkändes. Rättade två felaktiga TM-poster från `NMI` till `HSV`. Hunspell-undantag för funktionstyperna `Kurvad`, `kurvade`, `HSV-rymden` och samordningsformen `Blandnings-` dokumenteras. 985 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 80 fyllde 17 strängar om segmentåtgärder och färgblandning i gradientredigeraren. Den aktuella POT-filen och källkatalogen hämtades på nytt; källkatalogen är identisk med föregående version (3 407 poster; 271 översatta, 834 fuzzy och 2 302 oöversatta på Damned Lies). Platshållar- och markupkontrollen gav 0 avvikelser, `l10n-lint` gav 0 fel och 0 varningar, och Hunspell flaggade inga ord. 968 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 81 fyllde sex strängar om blandning av ändpunktsfärger, opacitet och gradientredigerarens beteende. POT och aktuell svenska PO hämtades på nytt; källkatalogen är oförändrad (3 407 poster; 271 översatta, 834 fuzzy och 2 302 oöversatta). DocBook-taggen bevarades, strukturkontrollen gav 0 avvikelser och `l10n-lint` gav 0 fel och 0 varningar. Hunspell flaggade endast den korrekta GIMP-sammansättningen `gradientredigeraren`, dokumenterad i `hunspell-undantag-batch-81.md`. 962 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.

Batch 82 fyllde tolv texter om ett exempel på gradientredigering. POT, aktuell svenska PO och aktivitetsstatus hämtades på nytt; POT och källkatalog är oförändrade, och Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. DocBook-taggar, menyetiketter och Skift-tangenten bevarades; strukturkontrollen gav 0 avvikelser och `l10n-lint` gav 0 fel och 0 varningar. Hunspell flaggade versal och gemen form av den etablerade sammansättningen `Gradientredigeraren`, dokumenterad i `hunspell-undantag-batch-82.md`. 950 synliga oöversatta strängar återstår. Ingen GNOME-inskickning.


Batch 83 fyllde 15 strängar om gradientdialogen. POT, svensk PO och aktivitetssida hämtades på nytt 2026-11-29; POT-hashen är oförändrad (`c5aec982…`). Aktivitetssidan visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Den lokala katalogen har nu 1 708 översatta, 702 fuzzy och 997 tomma poster; 935 synliga oöversatta strängar återstår (62 `@@image`-metadata lämnas tomma enligt källan). Strukturkontroll: 0 avvikelser; `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för GIMP-termer, gradientetiketter och sammansättningar dokumenteras i `hunspell-undantag-batch-83.md`. Ingen GNOME-inskickning.


Batch 84 fyllde 15 strängar om gradienthantering och CSS-export. POT, svensk PO och aktivitetssida hämtades på nytt 2026-11-29; POT-hashen är oförändrad (`c5aec982…`). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Lokalt: 1 723 översatta, 702 fuzzy och 982 tomma poster; 920 synliga strängar och 62 `@@image`-metadata återstår. Strukturkontroll: 0 avvikelser; `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för gradienttermer, CSS- och filformatnamn finns i `hunspell-undantag-batch-84.md`. Ingen GNOME-inskickning.


Batch 85 granskade 22 poster om gradientvisning, typsnittsval och XWD/XPM/XMC-export. 18 nya svenska översättningar; CSS-exemplet och tre formatetiketter behölls oförändrade. Strukturkontrollen gav 0 avvikelser; `l10n-lint` gav 0 fel och 0 varningar efter att CSS-kodexemplet undantagits från språkreglerna. Hunspell-undantag för kod-/formatprefix och typsnittsglyfen `Aa` dokumenteras i `hunspell-undantag-batch-85.md`. 898 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 86 radgranskade 31 poster om XMC- och XBM-export; 30 nya svenska översättningar och formatidentifieraren `xbm` behölls oförändrad. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för korrekta bildformat- och C-källkodstermer dokumenteras i `hunspell-undantag-batch-86.md`. 867 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 87 granskade 31 poster om XBM-masker, WebP-export, PlayStation TIM och TIFF-komprimering; 25 nya svenska översättningar. Format- och algoritmnamn bevarades. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för sammansättningar och tekniska etiketter dokumenteras i `hunspell-undantag-batch-87.md`. 836 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 88 granskade 34 poster om TIFF-komprimering, TGA-export och SVG-export; 32 nya svenska översättningar. Formatidentifierarna `tga` och `svg` behölls. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för bildformat, komprimeringsalgoritmer och rasterlager dokumenteras i `hunspell-undantag-batch-88.md`. 802 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 89 granskade 31 poster om Sun Raster-, SGI-, RGBE-, rådata- och QOI-export; 21 nya svenska översättningar. Format- och kanalidentifierare bevarades. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för formatnamn, rastergrafik och körlängdskodning dokumenteras i `hunspell-undantag-batch-89.md`. 771 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 90 granskade 31 poster om PSD, PostScript, Portable Anymap och PNG-export; 21 nya svenska översättningar. Formatidentifierare bevarades. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för bitmappar, filformat och korrekta sammansättningar dokumenteras i `hunspell-undantag-batch-90.md`. 740 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 91 granskade 31 poster om PNG-, PDF-, PCX-, PAT- och OpenRaster-export; 28 nya svenska översättningar. Formatidentifierare bevarades. Strukturkontrollen och `l10n-lint` godkändes utan avvikelser. Hunspell-undantag för filformat, bitmappar och korrekta sammansättningar dokumenteras i `hunspell-undantag-batch-91.md`. 709 synliga oöversatta strängar återstår; 62 `@@image`-metadata saknar översättning enligt källan. Ingen GNOME-inskickning.


Batch 92 granskade 31 poster om MNG-, JPEG XL- och JPEG-export; 30 nya svenska översättningar. Filändelsen `.jxl` behölls. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell flaggade endast formatnamn, parametern `Compression/maxError`, kodarvärdet `squirrel` och filändelser; undantagen är manuellt kontrollerade och dokumenterade i `hunspell-undantag-batch-92.md`. Nu återstår 678 synliga oöversatta strängar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 93 granskade 31 poster om JPEG-omstartsmarkörer, underprovtagning, DCT och JPEG 2000. 30 nya svenska översättningar; beteckningen `J2K` behölls oförändrad. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för formatnamn, MCU, DCT och färgtekniska sammansättningar dokumenteras i `hunspell-undantag-batch-93.md`. Nu återstår 647 synliga oöversatta strängar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 94 granskade 31 poster om ICO-/ICNS-format och HTML-tabeller. 28 nya svenska översättningar; `ico`, `icns` och `C` behölls oförändrade som format-/språkidentifierare. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för formatnamn, HTML-tagnamn och svenska sammansättningar finns i `hunspell-undantag-batch-94.md`. Nu återstår 616 synliga oöversatta strängar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 95 granskade 31 poster om HTML-tabeller, HEIF/AVIF, C-header, GIMP-penselrör och GIF-export. 29 nya översättningar; `HEJ2` och `AVIF` behölls som formatnamn. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för formatnamn, C-termer och bildformat dokumenteras i `hunspell-undantag-batch-95.md`. Nu återstår 585 synliga oöversatta strängar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 96 granskade 31 poster om GIF-bildrutehantering, penslar, FLI, FITS, farbfeld, OpenEXR, EPS och DICOM. 22 nya svenska översättningar; filformatidentifierare behölls oförändrade. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för filformat, produktnamn och tekniska sammansättningar finns i `hunspell-undantag-batch-96.md`. Nu återstår 554 synliga oöversatta strängar; 62 `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 97 granskade 31 poster om DDS-texturer och komprimeringslägen. 22 nya svenska översättningar. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel, 0 varningar; en informationsnotis om den oförändrade standardbeteckningen `BC3nm / DXT5nm`. Hunspell-undantag för komprimeringsformat och tekniska termer dokumenteras i `hunspell-undantag-batch-97.md`. 523 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 98 granskade 31 poster om okomprimerade DDS-färgformat. 17 nya svenska översättningar; formatkoderna behölls. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för pixel-/kanalformat dokumenteras i `hunspell-undantag-batch-98.md`. 492 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 99 granskade 31 poster om DDS-lager, kub-/volymmappningar, texturarrayer och mipmap-bilder. 31 nya översättningar. Lageridentifierarna i kubmappningsexemplen behölls exakt på engelska, så exportören kan känna igen dem. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag dokumenteras i `hunspell-undantag-batch-99.md`. 461 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 100 granskade 31 poster om mipmap-filter, kantövergång och gammakorrigering i DDS-exporten. 26 nya svenska översättningar; namnen på fem filter behölls. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell-undantag för filter-, färg- och texturtermer dokumenteras i `hunspell-undantag-batch-100.md`. 430 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 101 granskade 31 poster om Microsoft Windows-muspekare, C-källkod och färgad HTML-export. 29 nya svenska texter; `cur` och `GIMP_IMAGE_RUN_LENGTH_DECODE` behölls som identifierare. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-flaggar för filformat, kod och tekniska sammansättningar dokumenteras i `hunspell-undantag-batch-101.md`. 399 synliga oöversatta strängar återstår; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 102 granskade 31 poster om HTML/CSS-export, CEL/BMP och animerade Windows-muspekare. 29 nya svenska texter; `CEL` och `bmp` behölls som formatidentifierare. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för filformat, färgkanaler och tekniska enheter dokumenteras i `hunspell-undantag-batch-102.md`. 368 synliga oöversatta strängar återstår; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 103 granskade 31 poster om animerade pekare och ASCII-konst samt exportformat för HTML, skrivare, IRC och manualsidor. 30 nya svenska texter; HTML-kodetiketten behölls. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar; en informationsnotis gäller den avsiktligt oförändrade HTML-kodetiketten. Hunspell-undantag för teknik- och produktnamn finns i `hunspell-undantag-batch-103.md`. 337 synliga oöversatta strängar återstår; 62 `@@image`-metadata lämnas tomma enligt källan. Ingen GNOME-inskickning.




Batch 104 granskade 31 nya strängar om animeringsexport, exportdialogen och felkonsolen; 30 översattes, medan kommandonamnet `combine` behölls. Sju befintliga översättningar rättades: två tydliga term-/stavningsfel och fem fuzzy-rader om felkonsolens menyvägar och dialogtitlar. Fem fuzzy-markeringar togs bort efter kontroll mot aktuell POT. Strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar (sex informativa gränsnotiser). Hunspell-undantag dokumenteras i `hunspell-undantag-batch-104.md`. 306 synliga oöversatta strängar återstår; 62 oanvända `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 105 granskade 31 strängar om PostScript-export, mått och nya bilder/mallar; 29 nya svenska TM-par tillkom, medan de officiella namnen Millimeter och Encapsulated PostScript behölls. TM-förslag granskades och anpassades till GNOME-terminologi. DocBook-taggar, formatnamn och tal bevarades; strukturkontroll 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag för formatnamn och markup-splittrade sammansättningar finns i `hunspell-undantag-batch-105.md`. 275 synliga oöversatta strängar återstår; 62 källmarkerade oanvända `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 106 granskade 31 strängar om precision, färghantering och bakgrundsval för nya bilder. 30 nya svenska TM-par tillkom; den oförändrade UI-etiketten Precision behölls. En äldre TM-formulering för återgivningsmetod vid korrekturgranskning rättades. DocBook, namn och tal bevarades; strukturkontroll: 0 avvikelser. `l10n-lint`: 0 fel och 0 varningar. Hunspell-undantag dokumenterade i `hunspell-undantag-batch-106.md`. 244 synliga oöversatta strängar återstår; 62 tomma `@@image`-metadata lämnas enligt källan. Ingen GNOME-inskickning.

Batch 107 rättade tre fuzzy-poster i inställningshjälpen: `Image Thumbnails` → `Miniatyrbilder`, `Size of thumbnails` → `Storlek på miniatyrbilder` och en felaktig text om dokumenthistoriken. `l10n-lint`: 0 fel och 0 varningar. Hunspell-sv flaggade inga ord. DocBook-taggar och `linkend`-attribut bevarades exakt. Ny kontroll av Damned Lies stoppades av HTTP 429; senaste sparade POT-snapshot från 2026-11-29 användes. Ingen GNOME-inskickning.

Batch 108 rättade två fuzzy-etiketter: `Theme Preferences` → `Temainställningar` och `Select Theme` → `Välj tema`. `l10n-lint`: 0 fel och 0 varningar. Hunspell-sv flaggade inga ord. Inga platshållare eller markup i strängarna. Damned Lies svarade HTTP 429 på ny statuskontroll; sparad POT-snapshot användes.

Batch 109 rättade fem fuzzy-etiketter i gränssnittsinställningarna: `Interface` → `Gränssnitt`, `Preview` → `Förhandsgranskning`, `Navigation preview size` → `Storlek på navigeringsförhandsvisning`, `User Interface Preferences` → `Inställningar för användargränssnittet` och `Previews` → `Förhandsvisningar`. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar. API:t svarade HTTP 429; sparad POT-snapshot användes.

Batch 110 rättade fyra fuzzy-etiketter: `Input Devices Preferences` → `Inställningar för inmatningsenheter`, `Pointers and Paint Tools` → `Pekare och målarverktyg`, `Pointer mode` → `Pekarläge` och `Input Controllers Preferences` → `Inställningar för inmatningsenheter`. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar. Damned Lies fortsätter svara HTTP 429; senast sparade POT-snapshot användes.

Batch 111 rättade fyra fuzzy-poster: `Import Policies` → `Importpolicyer`, `Color profile policy` → `Importpolicy för färgprofiler`, `Export Policies` → `Exportpolicyer` och `Export File Type` → `Filtyp för export`. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar. HTTP 429 hindrade ny statuskontroll; sparad POT-snapshot användes.

Batch 112 rättade fem fuzzy-strängar om tangentbordsgenvägar. Källans platshållare jämfördes: den gamla felaktiga översättningen innehöll en extra `<placeholder-1/>`; den granskade översättningen tar bort den. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar. Ingen aktuell API-status på grund av HTTP 429.

Batch 113 granskade sex fuzzy-poster om bildfönster och zoom: `Image Windows Preferences` → `Inställningar för bildfönster`, `Dot for dot` behölls som `Punkt för punkt`, `Zoom` → `Zoom`, och tre felaktiga inställningsbeskrivningar rättades. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar efter att DocBook-taggar tagits bort. Inga markup-/platshållarmissar. HTTP 429 hindrade ny upstream-kontroll.

Batch 114 rättade fyra fuzzy-strängar: `Image Title and Statusbar Format`, `Image Title and Statusbar Format Preferences`, `The number of layers` och `Name of the color profile`. En fuzzy bildmetadatareferens lämnades orörd. `l10n-lint`: 0 fel/varningar; Hunspell-sv utan flaggningar. HTTP 429 hindrade ny aktuell statushämtning.

Batch 115 rättade sex fuzzy-etiketter om ikon- och hjälpsysteminställningar. `l10n-lint`: 0 fel/varningar. Hunspell-sv flaggade `ikontema`, en korrekt sammansättning som dokumenteras i `hunspell-undantag-batch-115.md`. HTTP 429 hindrade ny upstream-statuskontroll.

Batch 116 rättade sju fuzzy-poster om mappar: `Folders Preferences` → `Inställningar för mappar`, `Temporary folder` → `Temporär mapp`, `Brush Folders Preferences` → `Inställningar för penselmappar`, `System Folder` → `Systemmapp`, `Personal Folder` → `Personlig mapp`, `Select a Folder` → `Välj en mapp`, `Delete Folder` → `Ta bort mapp`. L10n-lint: 0 fel/varningar. Hunspell-sv utan flaggningar. API HTTP 429; sparad POT-snapshot användes.

Batch 117 rättade fem fuzzy-termer om kalibrering och zoom: `Zoom Quality` → `Zoomkvalitet`, `Calibration` → `Kalibrering`, `Monitor Resolution` → `Bildskärmsupplösning`, `Calibrate…` → `Kalibrera…` och `The Calibrate Dialog` → `Kalibreringsdialogrutan`. `Check size` lämnades fuzzy i väntan på tydligare kontext. L10n-lint: 0 fel/varningar; Hunspell-sv utan flaggningar. API HTTP 429; sparad POT-snapshot användes.

Batch 118 rättade nio fuzzy-strängar i dialogrute-, bild- och rutnätsinställningar. `l10n-lint`: 0 fel/varningar. Hunspell-sv flaggade `Snabbmaskens`, regelbunden genitivform av GIMP-termen `snabbmask`; undantaget är dokumenterat i `hunspell-undantag-batch-118.md`. API HTTP 429; sparad POT-snapshot användes.


Batch 119 löste den tidigare osäkra fuzzy-strängen `Check size` efter kontroll av GIMP-källkoden i `src/dialogs/prefs-display.xml`: inställningen gäller storleken på rutorna i transparensmönstret. Översättningen `Rutstorlek` stöds av GNOME-TM. Källutdraget sparas i `source/prefs-display.xml`. `l10n-lint`: 0 fel/varningar; Hunspell-undantaget för den korrekta sammansättningen dokumenteras i `hunspell-undantag-batch-119.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 120 rättade 22 fuzzy-strängar efter kontroll av XML-källkoden för gränssnitts-, rutnäts-, färghanterings- och rityteinställningar. `l10n-lint`: 0 fel och en dokumenterad varning eftersom den korrekta menystigen är Visa > Visa rutnät. Hunspell flaggade endast fyra giltiga termer eller böjningar; de dokumenteras i `hunspell-undantag-batch-120.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 121 rättade 11 fuzzy-strängar i dialogerna Pekare och Mönster efter kontroll av deras XML-källkod. L10n-lint: 0 fel/varningar; två informationsnotiser om att `<quote>`-markeringen flyttas runt den svenska rubriken. Hunspell flaggade endast den korrekta formen `dockningsbar`, dokumenterad i `hunspell-undantag-batch-121.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 122 rättade 22 fuzzy-strängar i dialogen Banor efter kontroll av XML-källkod och GNOME-TM. `l10n-lint`: 0 fel/varningar; två informationsnotiser om quote-markupens placering. Hunspell flaggade två giltiga sammansättningar/böjningsformer, dokumenterade i `hunspell-undantag-batch-122.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 123 rättade åtta fuzzy-strängar om kommandon för banor efter kontroll av XML-källkod och GNOME-TM. L10n-lint: 0 fel och 0 varningar; Hunspell-sv flaggade inga ord. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 124 rättade 23 fuzzy-strängar i Paletter-dialogen efter kontroll av XML-källkoden. L10n-lint: 0 fel/varningar; sju informationsnotiser om quote-markupens placering. Hunspell flaggade endast `dockningsbar`, vars giltiga böjning är dokumenterad i batch 121. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 125 rättade sju fuzzy-strängar i Palettredigerarens knapphjälp och snabbmeny efter kontroll av XML-källkoden. L10n-lint: 0 fel/varningar; Hunspell-sv flaggade inga ord. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.


Batch 126 rättade 15 fuzzy-strängar i dialogerna Öppna bild och Navigering efter kontroll av XML-källkoden. L10n-lint: 0 fel/varningar. Hunspell flaggade bara `dockningsbar`, dokumenterat i batch 121. 244 synliga oöversatta strängar återstår; 62 `@@image`-metadata är icke-översättbara. Ingen inskickning.
Batch 127 rättade 21 fuzzy-strängar i lagerdialogen. Alla strängar kontrollerades mot `layer-dialog.xml` och `new-layer.xml`; länktexterna följer GIMP:s UI-etiketter och inga källord utelämnades. `l10n-lint`: 0 fel/varningar; markup och platshållare: 0 avvikelser. Hunspell flaggade endast den etablerade GIMP-termen `Toningsrymd`, dokumenterad i `hunspell-undantag-batch-127.md`. 244 synliga oöversatta strängar återstår och 62 icke-översättbara `@@image`-poster lämnas tomma. Ingen GNOME-inskickning.
Batch 128 rättade fem fuzzy-poster i lagerdialogen. Källtexten jämfördes med GIMP:s XML-dokumentation och C-källkod: `Alpha to Selection` ersätter markeringen och är skilt från `Add Alpha to Selection`, som lägger till den. `l10n-lint`: 0 fel/varningar; markup/platshållare: 0 avvikelser; Hunspell: inga flaggningar. 244 synliga oöversatta strängar återstår; 62 icke-översättbara `@@image`-poster lämnas tomma. Ingen GNOME-inskickning.
Batch 129 rättade 20 fuzzy-strängar med förekomst i kanal- och markeringsdialogerna. Menynamn och operationernas skillnad mellan lägga till, subtrahera och skära kontrollerades mot GIMP:s hjälpkällor och `channels-actions.c`/`channels-commands.c`. `l10n-lint`: 0 fel/varningar; markup/platshållare: 0 avvikelser. Hunspell flaggade tre korrekta termer/sammansättningar, dokumenterade i `hunspell-undantag-batch-129.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-poster är icke-översättbara. Ingen GNOME-inskickning.
Batch 130 rättade sju fuzzy-strängar i kanalmenyn. Källkodens aktuella UI-etiketter, rätt menystig och länkidentifierare kontrollerades; `New Channel…` behåller ellipsen. `l10n-lint`: 0 fel/varningar; markup och platshållare: 0 avvikelser; Hunspell utan flaggningar. 244 synliga oöversatta strängar återstår; 62 `@@image`-poster är icke-översättbara. Ingen GNOME-inskickning.
Batch 131 rättade 15 fuzzy-strängar om PDF- och PostScript-import. GIMP:s hjälpkälla och `file-pdf-load.c`/`file-ps.c` bekräftar sidval, färgformat och separata text-/grafikinställningar för kantutjämning. `l10n-lint`: 0 fel/varningar; markup/platshållare: 0 avvikelser. Hunspell-undantagen `PostScript-bild` och `PostScript-import` dokumenteras i `hunspell-undantag-batch-131.md`. 244 synliga oöversatta strängar återstår; 62 icke-översättbara `@@image`-poster lämnas tomma. Ingen GNOME-inskickning.
Batch 132 rättade 15 fuzzy-strängar i penseldialogen efter kontroll av XML-källan och GIMP:s actions-källkod. Fullständiga menyvägar, knappen för penselval, tematisk förhandsvisning, urklippspensel och menynamn har översatts utan att utelämna källord. `l10n-lint`: 0 fel/varningar; markup och platshållare: 0 avvikelser. Tre Hunspell-termer/sammansättningar dokumenteras i `hunspell-undantag-batch-132.md`. 244 synliga oöversatta strängar återstår; 62 `@@image`-poster är icke-översättbara. Ingen GNOME-inskickning.
Batch 133 rättade 12 fuzzy-strängar i DDS-exportdialogen mot hjälpkällan och pluginens C-kod. Exporttyp, lagerval, genomskinlighetsindex och mipmap-filter verifierades. För `Wrap mode` används den kontextuella termen `Kantläge`, eftersom koden styr hur filtret hanterar prov utanför bildkanterna; TM-träffar som avser textombrytning behålls separat. `l10n-lint`: 0 fel/varningar; markup/platshållare: 0 avvikelser. Tre Hunspell-undantag dokumenterade. 244 synliga oöversatta strängar återstår; 62 `@@image`-poster lämnas tomma. Ingen GNOME-inskickning.


Batch 134 granskade och rättade tio fuzzy-strängar i histogramdialogen. Menyvägarna jämfördes ord för ord med aktuell DocBook-källa. GIMP-koden för kanal-, TRC- och skalemenyer bekräftar etiketterna. Översättningen behåller klicksteget, Histogram-menyalternativet och alla fem ikonplatshållare. Strukturkontroll och `l10n-lint`: noll avvikelser, fel eller varningar. Hunspell flaggade `dockningsbar` och `flikmenyknappen`; båda är korrekta sammansättningar och dokumenteras i `hunspell-undantag-batch-134.md`. Katalogen har 2 678 översatta strängar, 423 fuzzy och 244 synligt oöversatta. Totalt återstår 667 användarsträngar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.


Batch 135 radgranskade alla 43 fuzzy eller tomma användarsträngar i Buffertar-dialogen: tolv felaktiga fuzzy-texter rättades och 31 tomma strängar fylldes. Varje ord och menyväg jämfördes med hjälpkällan; åtgärdsetiketterna kontrollerades mot `buffers-actions.c` och `po/sv.po`. Källkoden bekräftar knappnamn och funktioner; alla markup-taggar och platshållare är bevarade. `l10n-lint` och strukturkontrollen gav noll avvikelser, fel eller varningar. Hunspell flaggade `dockningsbar`, `flikmenyknappen` samt böjningar av `rityta`; korrekta GIMP-termer dokumenterade i `hunspell-undantag-batch-135.md`. Katalogen har 2 721 översatta, 411 fuzzy och 213 synligt oöversatta strängar; 624 användarsträngar återstår. 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.
