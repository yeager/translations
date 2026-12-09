# PrusaSlicer 2.9.7 — svensk l10n under arbete

Arbetet började när PrusaSlicer 2.9.7 visade engelska etiketter i huvudfönstret trots att konfigurationsguiden var svensk. Den tidigare svenska katalogen kom från en annan PO-mall och täckte inte hela 2.9.7-källan.

## Senaste terminologigranskningen

- `N/A` ändrades från `Ej tillgängligt` till `Ej tillämpligt`. I källkoden används etiketten både för egenskaper som inte gäller en G-kodsfunktion och för valfria konfigurationsvärden utan värde. `Ej tillämpligt` fungerar i båda fallen. Kontrollera `sv-na-label-review.po` för referenserna.

## Filer

- `PrusaSlicer.pot` — källmall från upstream-taggen `version_2.9.7` (commit `450d70dd81c9b8990bc6bc8e690e31f82ddceb11`).
- `PrusaSlicer_sv.po` — full PO arbetskopia, uppdaterad mot den exakta mallen.
- `sv-ui-review.po` — aktuella granskade texter från huvudfönstrets centrala gränssnitt.
- `sv-plater-review.po` — granskade poster för Plater, objektlistan, objektmanipulering och skivnings-/exportflödet.
- `sv-shortcuts-review.po` — hela genvägsdialogens granskade strängar; l10n-lint gav 0 fel och 0 varningar.
- `sv-preferences-review.po` — granskade inställningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-factories-review.po` — granskade verktygs- och objektmenyer; l10n-lint gav 0 fel och 0 varningar.
- `sv-updatedialogs-review.po` — granskade versions- och konfigurationsuppdateringsdialoger; l10n-lint gav 0 fel och 0 varningar.
- `sv-objectlist-review.po` — granskade objektlistans felmeddelanden och åtgärder; l10n-lint gav 0 fel och 0 varningar.
- `sv-guiapp-review.po` — granskade appstart, profil- och konfigurationsflöden; l10n-lint gav 0 fel och 0 varningar.
- `sv-tab-review.po` — granskade profil- och skrivarinställningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-glcanvas-review.po` — granskade verktygstips, statistik och varningar i 3D-vyn; l10n-lint gav 0 fel och 0 varningar.
- `sv-physical-printer-review.po` — granskade dialogen för fysiska skrivare; l10n-lint gav 0 fel och 0 varningar.
- `sv-unsaved-review.po` — granskade dialoger för osparade ändringar och förinställningsjämförelser; l10n-lint gav 0 fel och 0 varningar.
- `sv-gcodeviewer-review.po` — granskade etiketter för G-kodvisning och utskriftstider; l10n-lint gav 0 fel och 0 varningar för ändrade poster.
- `sv-firmware-review.po` — granskade dialogen för installation av skrivarens fasta programvara; l10n-lint gav 0 fel och 0 varningar.
- `sv-printhost-review.po` — granskade kö- och överföringsdialoger för skrivarvärdar; l10n-lint gav 0 fel och 0 varningar.
- `sv-objectmanip-review.po` — granskad tooltip för koordinatsystem; l10n-lint gav 0 fel och 0 varningar.
- `sv-hints-review.po` — granskade hjälptips; l10n-lint gav 0 fel och 0 varningar.
- `sv-emboss-review.po` — granskade textpräglingsverktyget; l10n-lint gav 0 fel och 0 varningar.
- `sv-presethints-review.po` — granskade utskrifts- och kylningstips; l10n-lint gav 0 fel och 0 varningar.
- `sv-fullspectrum-review.po` — granskade virtuella extrudrar och filamentblandningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-measure-review.po` — granskade mätverktygets markeringar; l10n-lint gav 0 fel och 0 varningar.
- `sv-cut-review.po` — granskade snittverktyget, inklusive förbindare, snittplan och felmeddelanden; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-corrections.po` — 26 granskade etiketter och hjälptips för skrivare, profiler, färgbyten och filamenttider; ersätter felaktiga fuzzy-förslag och fyller några luckor.
- `sv-sla-support-review.po` — granskade verktyget för SLA-stödpunkter och dess kortkommandon; l10n-lint gav 0 fel och 0 varningar.
- `sv-fdm-support-review.po` — granskade FDM-verktyget för målning och blockering av stöd; l10n-lint gav 0 fel och 0 varningar.
- `sv-svg-review.po` — granskade SVG-präglingsverktygets filhantering, varningar, transformeringar och etiketter; l10n-lint gav 0 fel och 0 varningar.
- `sv-presetcombos-review.po` — granskade förinställningslistor, statusar och menyer för skrivare och material; l10n-lint gav 0 fel och 0 varningar.
- `sv-snapshot-review.po` — granskade dialogen för konfigurationsögonblicksbilder och dess versions-/kompatibilitetsuppgifter; l10n-lint gav 0 fel och 0 varningar.
- `sv-editgcode-review.po` — granskade dialogen för anpassad G-kod, platshållare och inställningskategorier; l10n-lint gav 0 fel och 0 varningar.
- `sv-wificonfig-review.po` — granskade Wi-Fi-konfigurationsfilens instruktioner, fält och felmeddelanden; l10n-lint gav 0 fel och 0 varningar.
- `sv-printhost-utils-review.po` — rättade anslutningsstatus och lagringsfel för OctoPrint och övriga skrivarvärdar; l10n-lint gav 0 fel och 0 varningar.
- `sv-notifications-review.po` — granskade notiser om uppdateringar, färgbyten, skrivbordsintegration och nedladdningslänkar; l10n-lint gav 0 fel och 0 varningar.
- `sv-systeminfo-review.po` — granskade dialogen för inskick av systeminformation, inklusive integritetstexten och valknapparna.
- `sv-sla-print-review.po` — granskade SLA-utskriftsfel, geometri och exponerings-/höjdgränser; l10n-lint gav 0 fel och 0 varningar.
- `sv-sla-steps-review.po` — granskade SLA-steg för urholkning, borrning, stödgenerering och förhandsvisning; l10n-lint gav 0 fel och 0 varningar.
- `sv-configmanip-review.po` — rättade konfigurationsmeddelanden om extruderingsbredd, spiralvasläge, stöd och rensningstorn; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-review-batch2.po` — 54 granskade etiketter och hjälptips för stöd, mönster, munstycken och SLA-inställningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-print-review.po` — radgranskade utskriftskontroller för byggvolym, rensningstorn, extrudrar och stabilitetsvarningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-plater-review-batch2.po` — kompletterade filinläsning, kompatibilitetsfel, objektuppdelning och modellvarningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-mmu-segmentation-review.po` — rättade flerfärgsmålningens färgval, penselinställningar och verktygstips; l10n-lint gav 0 fel och 0 varningar.
- `sv-simplify-review.po` — rättade verktyget för nätreducering, inklusive `%d`-platshållaren för triangelantal; l10n-lint gav 0 fel och 0 varningar.
- `sv-doubleslider-review.po` — granskade lagerreglagets snabbmenyer, färgbyten, extruderbyten och varningar.
- `sv-selection-bonjour-about-review.po` — rättade åtgärdsnamn i undo-historiken, Bonjour-enhetssökningens dialog och upphovsrätts-/licenstexter; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-template-vars-review.po` — granskade 104 etiketter och beskrivningar för makrovariabler, utskriftsmetadata, filamentåtgång och lagerkoordinater; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-host-thumbnails-review.po` — rättade åtta fuzzy verktygstips om första lagret, miniatyrbilder, skrivarvärdsautentisering och HTTPS-certifikat samt korrigerade interpunktion; l10n-lint gav 0 fel och 0 varningar.
- `sv-filament-purge-ramming-review.po` — radgranskade filamentmatning efter verktygsbyte, rensningsvolym och filamentpressning för skrivare med flera verktyg; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-perimeters-clearance-review.po` — rättade fyra fuzzy beskrivningar för extruderingsbredd, extra perimetrar och kollisionavstånd vid utskrift av enskilda objekt; l10n-lint gav 0 fel och 0 varningar (decimalformatet 1,125 är svenskt).
- `sv-printconfig-sequential-review.po` — granskade beskrivningen av sekventiell utskrift av enskilda objekt; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-infill-first-layer-review.po` — rättade tre fuzzy texter om utfyllnadsvinkel och första lagrets extruderingsbredd och hastighet; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-gcode-infill-review.po` — granskade etiketter för objektgränser i G-kod och utfyllnadsbredd; rättade procentbas och tre interpunktions-/språkfel i förankring och överlappning. l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-speed-json-host-review.po` — översatte saknad M205 Junction Deviation-text och rättade fem fuzzy texter om hastighetsgränser, JSON-makroparametrar och skrivarvärdstyp. Termlistan kompletterades med riktningsavvikelse och ryck; l10n-lint gav 0 fel och 0 varningar.
- `sv-gcode-warnings-review.po` — korrigerade fyra G-kodvarningar, inklusive återställda `%1%`/`%2%`-platshållare, och språkgranskade start-/slut-G-kod för filament; l10n-lint gav 0 fel och 0 varningar.
- `sv-arrange-settings-imgui-review.po` — rättade riktningar för XL-placering, rotation, geometriberäkning, återställning och kortkommandot för exakt värde; översatte informationen om sekventiell placering och lade till portal i termlistan. l10n-lint gav 0 fel och 0 varningar.
- `sv-bed-shape-dialog-review.po` — rättade inläsning av STL-form, bäddtextur och modell samt filväljarnas felaktiga beskrivningar; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-cli-transform-review.po` — granskade 48 CLI-etiketter och hjälptips för utskrift, modellinformation, export, transformering och kompatibilitetsregler; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-seam-skirt-temperature-review.po` — rättade nio poster om sömriktning, kjol, solid utfyllnad och automatisk temperaturhantering; l10n-lint gav 0 fel och 0 varningar och svlang gav 10/10 för de granskade meningarna.
- `sv-updates-ui-manager-review.po` — rättade uppdateringskällor, behörighetsmeddelanden, offline-import, filstatus och dialogrubriker; l10n-lint gav 0 fel och 0 varningar.
- `sv-background-slicing-process-review.po` — fyllde i exporterad SLA-sökväg och Windows-feltyper samt rättade felaktiga förslag för efterbehandling; l10n-lint gav 0 fel och 0 varningar.
- `sv-extruder-sequence-dialog-review.po` — rättade rubriker för extruderintervall och verktygssekvens samt kompletterade slumpmässig ordning, färgupprepning och sekvensknappar; l10n-lint gav 0 fel och 0 varningar.
- `sv-field-validation-review.po` — rättade parameteretiketter, procentfel, valideringsdialog, formatplatshållare och odefinierat värde; l10n-lint gav 0 fel och 0 varningar och svlang gav 10/10 för de granskade meningarna.
- `sv-sla-import-job-review.po` — översatte SLA-arkivimport, status och felmeddelanden; svlang gav 10/10. l10n-lint flaggade en interpunktionsskillnad eftersom källtexten saknar punkt i en fullständig mening.
- `sv-save-preset-dialog-review.po` — rättade externprofil- och aliasvalidering, namnkrockar och åtgärdsval för fysisk skrivare; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-cli-opengl-review.po` — rättade CLI-utdata, datakatalog, loggnivå, trådantal och OpenGL-inställningar samt fyllde i verktygstips; l10n-lint gav 0 fel och 0 varningar, svlang gav 10/10.
- `sv-printconfig-sla-tilt-review.po` — rättade två felaktiga profil-/temperaturförslag och översatte SLA-lutning, hartsflöde, trycksensorer och återfyllning; l10n-lint gav 0 fel och 0 varningar, svlang gav 10/10.
- `sv-printconfig-perimeter-retract-review.po` — rättade procentbasen för perimeterbredd, automatisk ökning av perimeterantal och återmatningshastighet; l10n-lint gav 0 fel och 0 varningar.
- `sv-gallery-review.po` — kompletterade och radgranskade galleriet för egna former, inklusive filval, miniatyrbilder och felmeddelanden; l10n-lint gav 0 fel och 0 varningar.
- `sv-desktop-integration-review.po` och `sv-configwizard-login-review.po` — översatte AppImage-integreringens instruktioner/fel och konfigurationsguidens inloggningstexter; l10n-lint gav 0 fel och 0 varningar.
- `sv-frequently-changed-review.po` — innehåller nu hela den radgranskade gruppen med ofta ändrade utskriftsinställningar; preciserade att stöd endast skapas i områden med stödtvingare.
- `sv-object-mesh-repair-review.po` — radgranskade pluralformer för meddelanden om nätreparation; rättade formuleringen för automatisk felreparation och fasetter. Poster med `msgstr_plural` var redan översatta; de hade felaktigt räknats som tomma i en tidigare inventering.
- `sv-windows-model-repair-review.po` — rättade fem fuzzy förloppsmeddelanden för Windows-algoritmens modellreparation; l10n-lint gav 0 fel och 0 varningar.
- `sv-mouse3d-review.po` — rättade fem fuzzy etiketter i 3Dconnexion-dialogen; l10n-lint gav 0 fel och 0 varningar.
- `sv-filereader-review.po` — ersatte fyra felaktiga fuzzy-förslag med källkodsriktiga filinläsnings- och modellfel; l10n-lint gav 0 fel och 0 varningar.
- `sv-hollow-gizmo-review.po` — rättade fem fuzzy etiketter i urholknings-/dräneringsverktyget och kompletterade ångra-historiktexten; l10n-lint gav 0 fel och 0 varningar.
- `sv-sla-import-dialog-review.po` — rättade fyra fuzzy poster för arkivval och import av modell/profil; l10n-lint gav 0 fel och 0 varningar.
- `sv-object-layers-review.po` — rättade fyra fuzzy rubriker och verktygstips för objektens höjdintervall; l10n-lint gav 0 fel och 0 varningar.
- `sv-object-settings-review.po` — rättade fyra fuzzy texter för objektets ytterligare parametrar och ångra-historik; l10n-lint gav 0 fel och 0 varningar.
- `sv-opengl-manager-review.po` — ersatte tre felaktiga fuzzy-förslag och översatte fyra meddelanden om grafikdrivrutiner, OpenGL-versioner och skuggprogram; l10n-lint gav 0 fel och 0 varningar.
- `sv-gui-config-substitutions-review.po` — översatte varningar om ersatta konfigurationsvärden och fel om ogiltiga namn; l10n-lint gav 0 fel och 0 varningar.
- `sv-preview-custom-gcode-review.po` — granskade färgbytesnotisen och dialogtexter för anpassad G-kod och utskriftspaus; l10n-lint gav 0 fel och 0 varningar.
- `sv-seam-painting-review.po` — rättade sex fuzzy texter för att måla, tvinga fram och blockera skarvar; l10n-lint gav 0 fel och 0 varningar.
- `sv-fuzzy-skin-review.po` — rättade fem fuzzy texter för målning av ruggig yta och dess ångra-historik; l10n-lint gav 0 fel och 0 varningar.
- `sv-http-certificate-review.po` — rättade tre fuzzy texter om SSL-certifikatlager, CA-paket och misslyckad CURL-initiering; l10n-lint gav 0 fel och 0 varningar.
- `sv-fdm-support-painting-review.po` — rättade tre fuzzy statustexter för målning av stöd i FDM-verktyget; l10n-lint gav 0 fel och 0 varningar.
- `sv-sysinfo-dialog-review.po` — rättade systeminformationsrubrik, svartlistade bibliotek, Eigen-vektorisering och urklippsknapp; l10n-lint gav 0 fel och 0 varningar.
- `sv-webview-dialog-review.po`, `sv-webview-panel-review.po` och `sv-webview-login-wizard-review.po` — rättade tre fuzzy strängar för Prusa-kontots inloggning och saknad webbläsare samt översatte nedladdningsaviseringens destination; l10n-lint gav 0 fel och 0 varningar.
- `sv-hint-notification-review.po`, `sv-arrange-jobs-review.po`, `sv-rotation-optimization-review.po` och `sv-object-data-review.po` — rättade felaktiga fuzzy-förslag för orienteringsoptimering, objektstatus och verktygstips samt översatte jobbstatiska texter; återställde även `%d` i instansnamnet; l10n-lint gav 0 fel och 0 varningar.
- `sv-emboss-jobs-review.po` och `sv-sequential-arrange-review.po` — rättade åtgärdsnamn för textprägling och sekventiell placering samt översatte felmeddelanden om textformer och bäddplacering; l10n-lint gav 0 fel och 0 varningar.
- `sv-bulk-export-review.po`, `sv-preset-archive-review.po`, `sv-downloader-review.po`, `sv-sla-archive-formats-review.po` och `sv-amf-review.po` — granskade filersättningar, lokala arkiv, nedladdningsdomäner, SLA-arkiv och AMF-versionstext; l10n-lint gav 0 fel och 0 varningar.
- `sv-cut-gizmo-review.po`, `sv-measure-gizmo-review.po`, `sv-multimaterial-gizmo-review.po`, `sv-sla-support-gizmo-review.po` och `sv-gizmos-manager-review.po` — rättade ångra-historikens verktygsnamn, in-/utträdesstatusar och varningar om aktiva verktyg; l10n-lint gav 0 fel och 0 varningar.
- `sv-gcode-postprocessor-review.po`, `sv-printobject-status-review.po`, `sv-simplify-cancel-review.po`, `sv-sla-bed-selection-review.po` och `sv-gcodeviewer-units-review.po` — rättade G-kodens efterbehandlarvarning, skivningsstatus, avbryttext, bäddval och meterbeteckning; l10n-lint gav 0 fel och 0 varningar.
- `sv-prusaconnect-review.po` och `sv-repetier-review.po` — översatte anslutningstest, uppladdningsfel och Repetier-svar med HTTP-status, meddelandetext och felplatshållare; l10n-lint gav 0 fel och 0 varningar.
- `sv-archive-preview-errors-review.po` — rättade arkivförhandsvisningens rubrik och ZIP-feltextens felaktiga platshållare; l10n-lint gav 0 fel och 0 varningar.
- `sv-gui-init-review.po`, `sv-step-import-dialog-review.po` och `sv-optionsgroup-review.po` — rättade startfel, STEP-importens `%1%`/`%2%`/`%3%`-platshållare och verktygstips för anpassad G-kod; l10n-lint gav 0 fel och 0 varningar.
- `sv-printconfig-remaining-review.po` — radgranskade de sista 22 fuzzy och tomma PrintConfig-texterna, inklusive extruderingsbredd, temperaturstyrning, automatiska stöd, SLA-harts och konfigurationsinläsning; rättade felaktig procentbas från munstycksdiameter till lagerhöjd; l10n-lint gav 0 fel och 0 varningar.
- `sv-xy-compensation-review.po` — rättade två varningar om inkompatibel XY-storlekskompensation och målade yteffekter; l10n-lint gav 0 fel och 0 varningar.
- `sv-final-fuzzy-completion-review.po` — rättade de sista åtta fuzzy och två tomma aktiva posterna, inklusive felaktiga platshållare för Prusa-kontots återförsök och tangentbordsgenvägar; l10n-lint gav 0 fel och 0 varningar.
- `sv-l10n-lint-cleanup-review.po` — rättade de 10 varningarna från helkatalogens l10n-lint, främst saknad interpunktion och extra slutpunkter; den fullständiga lintkörningen ger nu 0 fel och 0 varningar.
- `sv-msgdialog-information-review.po` — översatte informationsdialogens dynamiska titel från identisk engelska till `Information om %s`; platshållaren finns kvar och helkatalogens l10n-lint ger 0 fel och 0 varningar.
- `sv-windows-info-dialog-title-review.po` — lokaliserade den Windows-specifika titeln `%s info` till `Information om %s`; l10n-lint gav 0 fel och 0 varningar.
- `sv-prusaslicer-branding-consistency-review.po` — ersatte det äldre produktnamnet Slic3r med PrusaSlicer i 12 aktiva verktygstips; historiska upphovsangivelser behåller Slic3r; l10n-lint gav 0 fel och 0 varningar.
- `sv-gcode-viewer-file-associations-review.po` — översatte Windows-inställningarna för `.gcode`- och `.bgcode`-kopplingar med den svenska termen G-kodvisaren; l10n-lint gav 0 fel och 0 varningar.
- `sv-preset-updater-review.po` och `sv-preset-updater-wrapper-review.po` — radgranskade uppdateringsbekräftelser, nedladdningsstatus, versionskrav, käll- och profilfel samt fyllde i pluralmeddelandet om lokala källor; l10n-lint gav 0 fel och 0 varningar.
- `PrusaSlicer.mo` — kompilerad lokal katalog som också installerats i Flatpak-paketets svenska katalog.
- `sv-configwizard-review.po` — 112 verifierade konfigurationsguidetexter.
- `reviewed-mainframe.po` — de rättade posterna i huvudfönstrets menyer och dialoger.
- `sv-interface-additions.po` — den första, snävare uppsättningen UI-poster som installerades lokalt.
- `prusaslicer-terminology.csv` — projektspecifik termlista, kompletterad med SLA-material, skrivarvärd och fasett.
- `hunspell-sv-candidates.txt` — manuellt bedömda Hunspell-träffar för konfigurationsguiden.

## Framsteg och kontroller

Mallen innehåller 4 120 aktiva poster. Arbetsfilen har 4 120 översättningar, 0 fuzzy-poster och 0 tomma poster enligt `msgfmt --statistics`. Samtliga aktiva poster är översatta och inga fuzzy-poster eller tomma översättningar återstår. En fullständig kvalitetsgranskning av alla äldre översättningar återstår.

Samtliga poster i granskningsfilerna finns i upstream-källmallen. Platshållare som `%s`, `%d`, `%1%`, `%1$d`, HTML-taggar och pluralformer har bevarats. `l10n-lint` gav 0 fel och 0 varningar för Cut-batchen, SLA- och FDM-stödverktygen, SVG-verktyget, förinställningslistorna, ögonblicksbildsdialogen, G-kodsdialogen, Wi-Fi-dialogen, skrivarvärdarnas anslutningsmeddelanden och notiserna, SLA-utskriftsgrupperna, konfigurationsmeddelandena, PrintConfig-batcherna, utskriftskontrollerna, den andra Plater-batchen, flerfärgsmålningen och nätreduceringen; projektspecifika procentformat och svensk pluralböjning undantogs från generiska kontroller. Lagerreglaget gav 0 lintfel och 0 varningar. Selection, Bonjour och AboutDialog gav tillsammans 0 lintfel och 0 varningar; källfilerna har inga fuzzy eller tomma poster kvar. Makrovariablerna och utskriftsmetadata i PrintConfig.cpp gav också 0 fel och 0 varningar för de granskade posterna. Verktygstipsen för första lagret, miniatyrbilder, skrivarvärdsautentisering och HTTPS-certifikat gav 0 fel och 0 varningar. Filamentrensningen och filamentpressningen vid verktygsbyten gav 0 fel och 0 varningar. Perimeterbredd, extra perimetrar och kollisionavstånd gav 0 fel och 0 varningar; decimalformatet 1,125 behölls enligt svensk skrivkonvention. Sekventiell utskrift, utfyllnadsvinkel och första lagrets hastigheter gav också 0 fel och 0 varningar. G-kodens objektetiketter och utfyllnadsrelaterade poster gav 0 fel och 0 varningar. Hastighetsgränser, makroparametrar och skrivarvärdstyp gav 0 fel och 0 varningar. G-kodvarningar och platshållare gav 0 fel och 0 varningar. Placeringsdialogen och bäddformens dialog gav 0 fel och 0 varningar. CLI-hjälpen och modelltransformeringarna gav 0 fel och 0 varningar. Sömriktning, kjol, solid utfyllnad och automatisk temperaturhantering gav också 0 fel och 0 varningar. Uppdateringshanteraren gav 0 fel och 0 varningar. Bakgrundsskivningen gav 0 fel och 0 varningar; en informationsflagga om `%s` beror på svensk ordföljd. Extrudersekvensdialogen gav 0 fel och 0 varningar. Fältvalideringen gav 0 fel och 0 varningar; platshållaren `%s` har flyttats för att få naturlig svensk ordföljd. SLA-importens texter fick svlang 10/10; en lintflagga gäller saknad slutpunkt i källtexten. Dialogen för att spara förinställningar gav 0 fel och 0 varningar. CLI- och OpenGL-inställningarna gav 0 fel och 0 varningar och svlang 10/10. SLA-lutning och återfyllning gav 0 lintfel/varningar och svlang 10/10. Perimeterbredd, skript och retraktion gav 0 lintfel och 0 varningar. Galleriet för egna former fick 0 lintfel och 0 varningar. Skrivbordsintegreringen och konfigurationsguidens inloggningstexter fick också 0 lintfel och 0 varningar. Valen för ofta ändrade utskriftsinställningar och Windows-modellreparationens förloppsmeddelanden fick 0 lintfel och 0 varningar. `svlang` gav naturlighetspoängen 10/10 för de granskade meningarna i respektive granskad batch, med enstaka flaggningar av tekniska termer och formatplatshållare. `msgfmt --check` godkändes för hela arbetsfilen. Den fullständiga l10n-lint-körningen på hela arbetsfilen gav 0 fel och 0 varningar. Procentformat, pluralformer och numerisk överensstämmelse undantogs från generiska kontroller. En fullständig manuell kvalitetsgranskning av alla äldre översättningar återstår.

En tidigare misstanke om att sex felmeddelanden vid G-kodsexport saknades i POT-filen verifierades på nytt och avskrevs: samtliga finns i mallen med källhänvisningar och formatflaggor. Ingen upstream-felrapport behövs för detta. Ett separat fel om den tillåtna `testprusaverse.com`-domänen som saknas i Printables-nedladdningens feltext rapporterades i [PrusaSlicer #16424](https://github.com/prusa3d/PrusaSlicer/issues/16424). Den aktuella arbetskatalogen är kompilerad och installerad lokalt. Visuell kontroll efter omstart återstår. Flatpak körs här utan en tillgänglig X11- eller Wayland-skärm.
- `sv-infill-terminology-review.po` — termgranskning av mönster för utfyllnad; rättade sju aktiva översättningar från ”fyllningsmönster” till ”utfyllnadsmönster” enligt projektets termlista och kontrollerade mot PrusaSlicer 2.9.7-källmallen.

- `sv-print-stability-alerts-review.po` — justerade tre varningstexter efter kontroll av källkommentarerna: två översättningar av “floating” och en beskrivning av lösa extruderingar.

- `sv-overhang-tooltip-terminology-review.po` — rättade två verktygstips där “floating extrusion” avser en extrudering utan stöd (brygga), inte något som flyter.

- `sv-cli-loglevel-tooltip-review.po` — behöll källkodens fasta loggnivånamn och översatte den förklarande meningen om vilka meddelanden `loglevel=2` visar.

- `sv-sla-separation-pad-tooltips-review.po` — förbättrade två SLA-verktygstips om lagerlossning och sugeffekt i stödbasens hålrum efter kontroll mot källkoden.

- `sv-3mf-painting-compatibility-review.po` — förtydligade fyra versionsvarningar för målningsdata i 3MF-filer: stöd, skarvpositioner, ruggig yta och flera material; kontrollerade mot `Format/3mf.cpp`.

- `sv-seam-terminology-review.po` — standardiserade sju aktiva söm/skarv-översättningar till ”skarv” för perimeterslingans start-/slutskarv; lade till termen i projektets ordlista efter kontroll av GUI-källan.

- `sv-support-enforcer-terminology-review.po` — standardiserade en varning till ”stödtvingare”, i linje med modifierarens övriga UI-etiketter, och lade till termen i ordlistan.

- `sv-plural-custom-seam-terminology-review.po` — standardiserade båda pluralformerna i meddelandet om objekt med anpassad skarv efter att helkatalogens ordlistekontroll hittade kvarvarande ”söm”.

- `sv-build-volume-height-warnings-review.po` — samordnade tre höjdvarningar till ”byggvolymens maximala höjd” och skilde begreppet från utskriftsvolym; verifierat mot `Print.cpp`.

- `sv-upload-storage-error-consistency-review.po` — samordnade samma lagringsfel vid OctoPrint- och Prusa Connect-uppladdning; bevarade blanksteget som behövs före efterföljande feltext.

- `sv-filament-retraction-terminology-review.po` — standardiserade Retract/Unretract och deretraction-termer till ”retraktion/återinmatning” efter kontroll av G-kodvisarens rörelsetyper och filamentinställningarnas funktion.

- `sv-bed-temperature-extruder-review.po` — förtydligade att inställningen väljer extruderprofilen som styr bäddtemperaturen; verifierat mot G-kodsgenereringens temperaturval.

- `sv-discard-choice-consistency-review.po` — standardiserade fyra val för att kasta bort ändringar till ”förkasta”, i linje med övriga ändringsdialoger.

- `sv-printable-shortcut-review.po` — förenklade etiketten för kortkommandot P till ”Växla utskrivbarheten för markerade objekt”; bekräftade mot `KBShortcutsDialog.cpp` och `GUI_ObjectList.cpp` att genvägen ändrar utskrivbarheten för markerade objekt eller instanser.
- `sv-preferences-toolbar-sidebar-review.po` — radgranskade inställningarna för sidopanelens växlingsknapp och anpassad verktygsikonstorlek mot `Preferences.cpp`; förtydligade knappens båda lägen och rättade svensk meningsform i hjälptexten.
- `sv-preferences-general-labels-review.po` — rättade rubriken ”General” till ”Allmänt” som fristående namn på en inställningsflik och kompletterade bestämd form i ”Kom ihåg utdatamappen”; kontrollerat mot `Preferences.cpp` och `Tab.cpp`.
- `sv-support-warning-terminology-review.po` — rättade engelskpåverkade ”extrusioner utan stöd” till ”extruderingar utan stöd” i hjälpen för stödvarningen; verifierat mot `Preferences.cpp` och katalogens etablerade terminologi.
- `sv-login-topbar-label-review.po` — ersatte det vaga ”programmets överkant” med ”programmets övre verktygsfält” för inloggningsknappen efter kontroll av placeringen i `TopBar.cpp`.
- `sv-file-association-labels-review.po` — ändrade filkopplingarnas fyra etiketter för .3mf, .stl, .gcode och .bgcode till att tydligt ange valet av standardprogram; verifierat mot Preferences.cpp och GUI_App.cpp.
- `sv-auto-color-change-suggestion-review.po` — rättade inställningens innebörd: den visar ett förslag i en avisering och tillämpar inte färgbytet automatiskt; verifierat mot Preferences.cpp och GUI_Preview.cpp.
- `sv-free-camera-rotation-review.po` — preciserade att inställningen styr fri respektive begränsad kamerarotation, inte förflyttning eller panorering; verifierat mot Preferences.cpp, GLCanvas3D.cpp och Plater.cpp.
- `sv-mousewheel-zoom-tooltip-review.po` — ändrade mushjulets zoomhjälptext från en uppmaning till en beskrivning av kryssrutans effekt; kontrollerat mot Preferences.cpp och GLCanvas3D.cpp.
- `sv-camera-type-label-review.po` — gjorde alternativen i kortkommandotexten grammatiskt parallella: perspektivisk eller ortografisk kameratyp; verifierat mot KBShortcutsDialog.cpp och Preferences.cpp.
- `sv-view-settings-tooltips-review.po` — skrev om hjälptexterna för icke-manifolda kanter, omgivningskarta och mörkt läge till neutrala beskrivningar av kryssrutornas effekt; verifierat mot Preferences.cpp.
- `sv-default-font-size-button-review.po` — rättade verktygstipset för återställningsknappen från ”standardtypsnitt” till ”standardstorlek”; knappen återställer teckenstorleken till systemets standardvärde enligt Preferences.cpp.
- `sv-object-volume-order-label-review.po` — förtydligade att inställningen ordnar volymerna inuti ett objekt, inte objektens volymer; verifierat mot Preferences.cpp och GUI_ObjectList.cpp.
- `sv-manipulation-axis-color-label-review.po` — utökade etiketten till att omfatta både axelnamn och värden, som färgsätts i manipuleringspanelen; verifierat mot Preferences.cpp och GUI_ObjectManipulation.cpp.
- `sv-windows-system-menu-review.po` — preciserade att systemmenyvalet gäller Windows och rättade varningens betydelse: vissa skärmskalningar kan göra menyn mindre snygg, inte felaktig; verifierat mot Preferences.cpp.
- `sv-world-coordinate-labels-review.po` — standardiserade tre transformationsetiketter till ”världskoordinater” i stället för det otydliga ”värld”; verifierat mot GUI_ObjectManipulation.cpp och jämfört med koordinatvalet ”Världskoordinater”.
- `sv-left-handed-mirror-tooltip-review.po` — förtydligade varningen för speglad orientering med termen ”vänsterhänt koordinatsystem”; verifierat mot GUI_ObjectManipulation.cpp och svensk 3D-terminologi.
- `sv-model-part-terminology-review.po` — standardiserade fem fel-/delningsmeddelanden från ”solid del” till ”modelldel” där källkoden använder volymtypen MODEL_PART; lade till model part/solid part i projektordlistan och verifierade hela PO-filen med fokuserad glossary-lint (0 fel, 0 varningar).
- `sv-cut-operation-terminology-review.po` — samordnade dialoger, knapp och pluralnotis kring `cut` till ”delning/delningsinformation”; ersatte ”utskuret objekt” och ”snittinformation” där källan avser objekt i en delningsoperation, samt rättade modellkonsistensvarningen. Verifierat mot GUI_ObjectList.cpp, Plater.cpp och NotificationManager.cpp; fokuserad l10n-lint och glossary-lint gav 0 fel och 0 varningar.
- `sv-retain-one-instance-action-review.po` — ändrade etiketten för att ta bort instanser så den anger att en instans blir kvar; verifierat mot `del_instances_from_object` i GUI_ObjectList.cpp.
- `sv-reset-object-settings-review.po` — ändrade historiktexten till ”Återställ inställningar” eftersom borttagningsåtgärden anropar `m_config->reset()` och återställer värden; verifierat mot GUI_ObjectList.cpp.

- `sv-multimaterial-painting-terminology-review.po` — ersatte den missvisande termen ”flerfärgsmålning” med ”målning av flera material” i verktygsnamn, historik och felmeddelanden; behöll åtgärdsnamnet ”Måla flera material”. Verifierat mot PrusaSlicers MMU-segmenteringsverktyg, som tilldelar målade ytor till extrudrar/material och även visar färgverktyg. Termlistan uppdaterades.

- `sv-template-filament-and-storage-warning-review.po` — rättade en felaktig notis om mallförinställningar för filament (anteckningshjälpen hade kopierats in av misstag), verifierade pluralformerna mot Plater.cpp och samordnade lagringsfeltexten för OctoPrint och Prusa Connect.

- `sv-emboss-data-preservation-review.po` — tog bort ”ruggig yta” från varningen efter ändrad präglad text, eftersom källkoden endast nämner anpassade stöd, skarvar och målning av flera material; kontrollerat mot `GLGizmoEmboss.cpp`.

- `sv-gizmo-clear-markings-review.po` — ändrade verktygsknappen från ”Avmarkera allt” till ”Rensa alla markeringar”; den nollställer fasettmarkeringar i verktygen för stöd, skarvar och ruggig yta, inte markeringen av objekt. Verifierat mot `GLGizmoFdmSupports.cpp`, `GLGizmoSeam.cpp` och `GLGizmoFuzzySkin.cpp`.

- Uppdaterade även strängen `Reset selection` till ”Rensa markeringarna”; källkoden använder den som ångrahistorik när verktygen återställer alla fasettväljare.

- `sv-gcode-tooltip-note-punctuation-review.po` — tog bort utropstecknet i översättningen ”Obs”, eftersom `DoubleSliderForLayers.cpp` själv lägger till `!` när verktygstipset byggs.

- `sv-mesh-repair-plural-review.po` — radgranskade singular- och pluralformer för automatiskt reparerade nätfel, fasetter och kanter mot räknelogiken i `GUI_ObjectList.cpp`; inga översättningsändringar behövdes i den här delgranskningen.

- `sv-cut-connector-types-review.po` — skiljde `Dowel` (styrpinne, separat genererad pinne) från `Plug` (plugg, integrerad förbindare) och ändrade verktygs-/CLI-etiketten `Cut` från ”Klipp ut” till ”Skär”. Verifierat mot `GLGizmoCut.cpp` och `CutUtils.cpp`; ordlistan uppdaterades.

- `sv-cut-gizmo-labels-review.po` — samordnade skärverktygets position, plan, resultat och åtgärdsval: ”Snittplanets position”, ”Delningsresultat”, ”Dela upp i” och ”Utför delning”; benämningar kontrollerade mot kodens val mellan objekt och delar. Termlistan kompletterades.

- `sv-support-interface-term-review.po` — rättade ”gränssnitt för stöd” till ”stödmaterialets gränsskikt”; detta avser stödmaterialets interface-lager i en extruderingsbegränsning, inte ett programgränssnitt. Harmoniserat med befintliga inställningar och termlista.

- `sv-support-interface-distance-review.po` — harmoniserade verktygstipsets ”kontaktyta” med ”stödmaterialets gränsskikt”, samma term som används för support material interface i inställningar och G-kodvisaren.

- `sv-support-cubic-infill-review.po` — ändrade utfyllnadsmönstret `Support Cubic` från ”Kubiskt stöd” till ”Stödkubisk”; mönstret ger stöd åt topplager och är inte stödmaterial. Termlistan uppdaterades.

- `sv-sla-add-support-point-review.po` — rättade pluralformen ”Lägg till stödpunkter” till singular ”Lägg till stödpunkt”; ett klick lägger till en punkt, medan den separata Delete-åtgärden tar bort markerade punkter. Termlistan kompletterades.

- `sv-catalog-audit-review.po` — kompletterande kataloggranskning: verifierade att aktiva singular- och pluralposter är översatta, kontrollerade linterträffar för platshållare/procenttecken och bekräftade menytermerna ”Arkiv” och ”Redigera” samt svenska facktermer med engelsk identisk stavning. Ingen ytterligare ändring av huvudkatalogen behövdes i den här delgranskningen.

- `sv-remaining-time-setting-review.po` — ändrade ”Stöder återstående tid” till ”Skriv återstående tid i G-koden”. Kryssrutan aktiverar export av M73-data, vilket verifierades mot `PrintConfig.cpp` och `GCodeProcessor.cpp`.

- `sv-support-enforcer-only-review.po` — preciserade etiketten till ”Skapa stöd endast i framtvingade områden”; verifierat mot nyckeln `support_enforcers_only` och dess källhjälp i `PrintConfig.cpp`.

- `sv-preset-comparison-button-review.po` — förtydligade knappverktygstipset i jämförelsen av förinställningar: ”Klicka här” blev ”Klicka på den här knappen” och valet beskrivs som samma förinställning på båda sidorna. Verifierat mot `UnsavedChangesDialog.cpp`.

- `sv-mesh-repair-terminology-review.po` — ändrade ”ogiltig fasett” till ”degenererad fasett” och ”bakvänd kant” till ”felriktad kant”, i singular och plural. Verifierat mot `GUI_ObjectList.cpp` och `TriangleMesh.hpp`; ordlistan uppdaterades.

- `sv-measure-edit-to-scale-review.po` — ändrade verktygstipset ”Redigera skalning” till ”Ange nytt mått för att skala objektet”; verifierat mot måttfältet och skalningsåtgärden i `GLGizmoMeasure.cpp`.

- `sv-measure-tool-terminology-review.po` — radgranskade mätverktygets etiketter för hörnpunkter, kanter, plan, cirklar, markeringar och avstånd mot `GLGizmoMeasure.cpp`. Inga ytterligare terminologiändringar behövdes i den gruppen.

- `sv-preset-comparison-dialog-review.po` — radgranskade jämförelsedialogens texter och ersatte den onaturliga frasen ”nya ändrade förinställningarna” med ”de ändrade förinställningarna”. Kontrollerat mot `UnsavedChangesDialog.cpp`.

- `sv-configuration-snapshot-terminology-review.po` — harmoniserade menykommandot ”Take Configuration Snapshot” till ”Skapa en ögonblicksbild av konfigurationen”; granskade även övriga aktiva snapshot-strängar och lade till snapshot/ögonblicksbild i ordlistan.

- `sv-firmware-terminology-review.po` — harmoniserade firmware-relaterade texter med projektordlistans ”inbyggd programvara”; förtydligade dialogrubriken och etiketten för HEX-filen.

- `sv-firmware-terminology-review.po` — harmoniserade firmwaredialogen med projektordlistans ”inbyggd programvara”; förtydligade dialogrubriken, filväljaren och installeringsknappen. Granskade övriga texter i dialogen mot källkoden.

- `sv-update-dialogs-review.po` — radgranskade uppdateringsdialogens texter; ändrade kryssrutan för nya versioner från ”Meddela inte … igen” till ”Visa inte aviseringar om nya versioner”. Verifierat mot `UpdateDialogs.cpp`.

- `sv-preset-updater-review.po` — radgranskade status- och feltexter för `PresetUpdater` och `PresetUpdaterWrapper` mot koden för snapshot, validering, hämtning och installation. Inga ytterligare ändringar behövdes i den här delgranskningen.

- `sv-config-wizard-review.po` — radgranskade konfigurationsguidens texter mot `ConfigWizard.cpp`; ändrade ”Print Diameters” från ”Utskriftsmått” till ”Utskriftsdiametrar” för att behålla ämnesinformationen.

- `sv-file-archive-reader-review.po` — radgranskade arkivförhandsvisningens knappar och modellfilernas feltexter mot `FileArchiveDialog.cpp` och `FileReader.cpp`; PO-strängarna är korrekta. Dokumenterade engelska kolumnrubriken `filename` som en upstream-kodfråga: den skickas som literal till `AppendTextColumn` och kan därför inte översättas från PO.

- `sv-zip-appupdater-review.po` — radgranskade ZIP-feltexter och appuppdaterarens hämtningsfel mot `miniz_extension.cpp` och `AppUpdater.cpp`; ändrade fyra ZIP-termer för korrekt svensk tekniktext. Fullkatalogen kompilerades igen (4 120 översatta poster); `msgfmt --check` passerade. l10n-lint gav 0 fel och sju falska procentvarningar för PrusaSlicers `%1%`-platshållare.

- Uppdaterade `sv-sla-import-job-review.po`: ändrade felmeddelandet om saknat SLA-objekt från ”läsa in”/”lagerbilder” till ”återskapa”/”utskriftslagren”, verifierat mot `SLAImportJob.cpp` och `SL1.cpp`, där lagerkonturer används för att återskapa nätet.

- `sv-wipe-tower-dialog-review.po` — radgranskade rensningstornets rensningsmatris och filamentpressningsdialog mot `WipeTowerDialog.cpp`; förtydligade riktningarna till ”Från extruder”/”Till extruder” och rättade beskrivningen av filament som extruderhjulet tuggar sönder vid felaktig inställning.

- `sv-buttons-msgdialogs-ticks-review.po` — radgranskade färgpalettbeskrivningar, fel-/varningsrubriker och G-kodmarkeringarnas varningar mot `ButtonsDescription.cpp`, `MsgDialog.cpp` och `TickCodesManager.cpp`; förbättrade rubrikerna till ”Fel i %s”, ”Varning från %s” och ”Beskrivning av knapp- och textfärger”.

- `sv-desktop-integration-gallery-review.po` — radgranskade skrivbordsintegreringens feltexter och dialog samt formgalleriets filväljare och felmeddelanden mot `DesktopIntegrationDialog.cpp` och `GalleryDialog.cpp`; förtydligade AppImage-sökvägsfel, programmenyn och felaktiga bild-/modellfiler.

- `sv-connectivity-duet-flashair-review.po` — radgranskade anslutnings- och uppladdningstexter för Duet och FlashAir mot respektive skrivarvärdsklient; förtydligade Connect-begäran och att FlashAir-testet bekräftar uppladdning.

- `sv-notifications-snapshot-ramming-review.po` — radgranskade notisstatusar, singular-/pluralmeddelanden om inlästa objekt, konfigurationsögonblicksbildens fel och filamentpressningsdiagrammet; standardiserade uppladdningsstatusarna till ”UPPLADDAT” och ”Avbryt uppladdning”. Ordlistan fick `upload` och `volumetric speed`.

- `sv-final-catalog-gaps-review.po` — granskade kvarvarande poster för mesh, efterbehandling, SLA-stödbas, objektplacering och sökfilter mot källkoden; ändrade meshens antal sammanhängande komponenter, förtydligade att G-kodsskript ska skriva till samma fil och rättade övriga etiketter. Ordlistan kompletterades.

- Synkroniserade äldre reviewkopior för G-kodsinfill, gränssnittssökning och rensningstorn med huvudkatalogens nuvarande översättningar. En nyckel- och pluralformsjämförelse av alla aktiva poster mot samtliga review-PO:er visar 0 poster utan kopia och 0 kopior med inaktuell översättning. `svlang consistency` och `svlang skrivregler` passerade för hela PO-filen.

- Rättade ett avslutande blanksteg i Prusa Connects uppladdningsfel; källan lägger direkt efteråt till två radbrytningar, och blanksteget skapade därför en onödig blank före tomraden. Synkroniserade tillhörande review-PO-kopior.

- Rättade två Hunspell-flaggade men tekniskt verifierade sammansättningar: `Area fill` blev ”Yttäckningsgrad” (SLA-lagrets andel av byggytan) och `pillar base cone` blev ”konen vid pelarens bas”. Uppdaterade reviewkopior och termlista.

- `sv-hunspell-followup-review.po` — dokumenterar två Hunspell-flaggade men källkodskontrollerade termer: ”Yttäckningsgrad” för SLA-lagrets andel av byggytan och ”konen vid pelarens bas” för stödgeometri.

- Rättade `Skew ratio` från ”Skevvinkel” till ”Skevningskvot” efter kontroll av GLGizmoEmboss: värdet är en lutningskvot som styr kursivering, inte en vinkel. Termlistan uppdaterades.

- `sv-connectivity-duet-flashair-review.po` — tog bort en avslutande punkt i ”Failed to parse a Connect reply”, eftersom källtexten saknar punkt. Bekräftat mot `Duet.cpp`.

- `sv-draft-shield-terminology-review.po` — ersatte ”draghuv” med ”vindskydd” för Draft shield. Källkoden anger att kjolen skyddar ABS/ASA-utskrifter från vinddrag; synkroniserade huvud-PO:n, två befintliga review-PO:er och termlistan.

- Korrigerade kongruensen i vindskyddsverktygstipset från ”vindskyddet är aktiv” till ”vindskyddet är aktivt” i huvud-PO:n och alla tre review-PO-kopior.

- `sv-skirt-minimum-label-review.po` — ändrade ”Varv (minimum)” till ”Minsta antal varv” för att göra inställningsetiketten tydlig och naturlig svenska; verifierat mot `PrintConfig.cpp`.

- `sv-color-change-data-wording-review.po` — förbättrade tre dialogtexter om sparade färgbyten: ”De sparade uppgifterna om färgbyten gäller …”. Verifierat mot lägeshanteringen i `TickCodesManager.cpp`; uppdaterade den befintliga reviewkopian.

- Utökade `sv-hunspell-followup-review.po` och termlistan med källkontrollerade PrusaSlicer-termer: båganpassning, decimeringsgrad, glappfyllning, bikakemönster, enlagersläge, stifthuvud, perimetergenerator, spolvikt och överhängsperimeter.

- `sv-hunspell-followup-review.po` — rättade ”knutavvikelse” enligt termlistans ”riktningsavvikelse”, ”icke-manifolda kanter” till den etablerade formen ”icke-manifoldkanter”, förtydligade perimeterbanan i lagret ovanför och skrev om ZIP-felet som ”Återanropet för skrivning misslyckades”. Kontrollerat mot källkod och svenska FOSS-termer.

## Senaste källkodsgranskning

- `sv-cut-review.po` — översatte den kvarvarande engelska formetiketten ”Hexagon” till ”Sexhörning”. Källkoden visar att etiketten är ett val av förbindarform, parallellt med ”Triangel”, ”Kvadrat” och ”Cirkel”; synkroniserade huvud-PO:n och termlistan.

I PrusaSlicer 2.9.7:s SLA-inställningar korrigerades `connector sticks` till **förbindarstavar**. Avstånd, bredd och inträngning beskriver nu stavarna, och inträngningen anges korrekt i modellkroppen. Detta verifierades mot `PrintConfig.hpp`, `PrintConfig.cpp` och användningen i `SLAPrint.cpp`.

I filamentfliken ändrades gruppnamnet `Filament properties` från **Filamentegenskaper** till **Filamentdata**, eftersom källkoden använder det för hela gruppen med filamentinställningar.

Tre aktiva texter om `printable state` skrevs om till verbfraser: ikontipsen säger nu att man ändrar om objektet ska skrivas ut, och kortkommandot att man växlar om markerade objekt ska skrivas ut.
Även motsvarande hjälptips om samma funktion använder nu “Växla om objektet ska skrivas ut”.

Vid granskning av `ramming` preciserades volymetiketterna: volymen som ska extruderas före verktygsbytet och den totala volym som redan extruderats benämns nu filamentvolym/extruderad filamentvolym. Processnamnet filamentpressning behölls där källan avser själva ramming-funktionen.

SLA-materialets inställningssida fick den konsekventa benämningen **SLA-materialprofil** i stället för “Materialutskriftsprofil”, i linje med innehållet och termlistan.

Vid lintgranskning justerades interpunktionen i ett två-radigt gallerifelmeddelande enligt källan. PrusaConnect-strängen som fogas ihop med ytterligare felinformation bevarar nu sitt källkodsstyrda avslutande blanksteg i samtliga PO-kopior.
Lintvarningarna för interpunktion och felaktigt blanksteg i feltexterna har åtgärdats; antalet rapporterade varningar sjönk från 231 till 229. Kvarvarande konsistensnotis gäller avsiktligt olika avslut i två källsträngar som fogas ihop på olika sätt.

Präglingsverktygets `Keep up`-knapp översattes om till **Håll texten upprätt**. Källkoden visar att knappen låser textens rotation vid förflyttning längs modellen och håller textens uppåtriktning längs skrivarens Y-axel.

`Deretraction Speed` ändrades från “Återmatningshastighet” till **Återinmatningshastighet** så att inställningen använder samma term som övriga återinmatningssträngar.

`Deretraction Speed` använder nu **Återinmatningshastighet** i hela gränssnittet. De 179 fuzzy-posterna och 127 tomma posterna i `sv-printconfig-review.po` kompletterades med exakt matchande, granskade översättningar från huvudkatalogen. Granskningsfilen har nu 0 fuzzy och 0 tomma aktiva poster; l10n-lint rapporterar 0 fel och 12 varningar efter interpunktionssynkningen med huvudkatalogen.

Resterande fuzzy-markeringar i fyra komponentgranskningar (`gcodeviewer`, GUI-konfigurationssubstitutioner, Plater och söm/kjol/temperatur) ersattes med de exakta, granskade översättningarna från huvudkatalogen: 41 poster totalt. Inga aktiva fuzzy-poster återstår i projektets PO-filer; obsolete poster har lämnats orörda.
PrintConfig-granskningskopian bevarar nu även det avslutande blanksteget i tipstexten om hastighet för solid utfyllnad ovanför bryggor, i enlighet med källan och huvudkatalogen.

Hjälptipset om skarvmålning använder nu **perimeterbana** för `perimeter loop`, i linje med termlistan.

Kongruensen i retraktionsdialogens första mening rättades: **Rensning är inte tillgänglig**.

## wxWidgets-katalog för PrusaSlicer 2.9.7

Granskade den wxWidgets-katalog som följer med PrusaSlicer 2.9.7 mot källkoden och installerade den lokalt i Flatpak-paketets `localization/wx_locale/sv.mo`. PO-filen har nu 2 035 aktiva poster; samtliga är översatta och inga fuzzy-markeringar eller tomma aktiva poster återstår. Alla 332 obsolete-poster är oförändrade. De tidigare 96 fuzzy och 123 tomma posterna kompletterades. Rättade även felaktiga översättningar, bland annat decimaltecken på numeriska tangentbordet, parenteser, minimibredd, dokumentationsförfattare, typkonvertering, tvärgående pappersformat och kodsidan CP 866.

`msgfmt --check-format` godkändes efter kompletteringen av kontextposter. wx-katalogen har nu 2 035 aktiva poster; l10n-lint rapporterar 0 fel och 5 dokumenterade varningar: fyra om punkten i tangenten `Num .` och en om det avsiktliga mellanslagsprefixet `Num ` i `KP_`-tangentnamn. `svlang` hittade inga anglicismer. Stavningskontrollen flaggar `xxxx`, vilket är en oförändrad källplatshållare för symbolfonten; övriga Hunspell-förslag är tekniska namn, kodsidetermer, acceleratorfragment eller ord som saknas i ordlistan.

Den granskade wxWidgets-PO:n sammanfogades även med projektets svenska huvud-PO enligt PrusaSlicers CMake-regler. Den första kombinerade MO-filen innehöll 5 902 meddelanden; efter kompletteringen av kontextbundna poster innehåller den 6 066. Den installerades som `localization/sv/PrusaSlicer.mo`, vilket är katalogen som `GUI_App::load_language()` laddar med `AddCatalog(SLIC3R_APP_KEY)`. Den fristående `wx_locale/sv.mo` uppdaterades också. PrusaSlicer behöver startas om för att läsa de nya katalogerna.

Vid fortsatt helkatalogsgranskning skrevs hintet om skalens tjocklek om från den svårtolkade sammansättningen ”topp-/botten-skaltjocklek” till ”Tjockleken på topp- och bottenskalet kan inte visas eftersom lagerhöjden är ogiltig.” Källan är `PresetHints.cpp:274`; huvud-PO:n och dess befintliga review-PO är synkroniserade.
PrusaSlicers `shell`-termer för de solida topp- och bottenlagren standardiserades till **skal**, **toppskal** och **bottenskal** i huvudkatalogen och PrintConfig-reviewkopian. Detta skiljer dem från väggar/perimetrar och från CAD-verktyget för urholkning; ordlistan dokumenterar kontexten.
Helkatalogskontrollen hittade också interpunktionsskillnaden i hintet ovan; den nya formuleringen behåller nu källans kolon.


Aktuell helkatalogsgranskning i l10n-lints standardläge omfattade alla 4 120 aktiva huvudposter: 0 fel och 229 varningar. Av dem gäller 227 regeln för mellanslag kring `%1%`-platshållare som inte är procenttal, och två gäller identiska svenska pluralformer av ”förbindare”. PrintConfig-reviewkopian har 0 fel och 12 varningar: tio heuristiska kolonflaggor i omskrivna exempel/fraser och två `%1%`-platshållarflaggor. Huvudkatalogen klarar `svlang` skrivregler, anglicismkontroll och konsistenskontroll.


Helmappan kördes genom l10n-lint i standardläge: 209 PO-filer och 12 787 aktiva poster, 0 fel och 530 varningar (den avsiktligt ofärdiga `wx-locale-sv-before-review.po` undantogs). Granskningen fyllde 37 saknade poster och två pluralformer i `sv-plater-review.po`, synkroniserade en saknad radbrytning i `sv-ui-review.po` och 21 äldre reviewposter vars interpunktion eller översättning avvek från huvud-PO:n. Källkodskontrollen av Plater avslöjade även en inaktuell pluralöversättning i `sv-plater-review-batch2.po`: den felaktiga anteckningstexten ersattes med singular/plural-formerna för mallförinställningar. Ändringarna är sparade och obsolete-poster har inte rörts. Full lintdata finns i `l10n-lint-all-po.json`. Resultaten från 2026-12-08 finns i `sv-full-catalog-audit-2026-12-08.json`.

En separat jämförelse mellan huvudkatalogen och dess aktiva reviewkopior hittade 212 äldre översättningar i 58 PO-filer. Alla kopior synkroniserades mot den nuvarande huvud-PO:n genom exakt matchning av kontext, källtext och pluralform. Efter omläsning finns inga avvikande översättningar kvar i reviewkopior för poster som också finns i huvudkatalogen. Obsolete-poster lämnades orörda. `review-copy-sync-2026-12-08.json` redovisar filantal och poster per fil.

## Helkatalogsgranskning 2026-12-08

Skapade `sv-full-catalog-audit-review.po` med de poster och termer som kontrollerades mot PrusaSlicer 2.9.7-källkoden. Katalogen har samma 4 120 aktiva källposter som upstream-mallen, inga fuzzy eller tomma singularposter och klarar `msgfmt --check-format`. Den inledande granskningen gav inga säkra ändringar; en senare radkontroll mot Print.cpp hittade och rättade pluralformen i varningen om olösliga stöd. De 41 poster som gettext visar med tomt `msgstr` är pluralposter med båda svenska formerna ifyllda.

Verifierade att den installerade Flatpak-katalogen (`localization/sv/PrusaSlicer.mo`) matchar samtliga 4 120 översättningar i arbets-PO:n, inklusive pluralformer. De ytterligare 1 782 aktiva posterna i den installerade MO:n kommer från wxWidgets-katalogen och sammanfogas enligt `CMakeLists.txt` med `msgcat --use-first`. wxWidgets-katalogen hade då 1 891 aktiva poster och klarade formatkontrollen; senare kompletterades ytterligare 144 kontextbundna poster.

Kontrollerade även användarens stilval: ingen förekomst av ”Vänligen” eller ”Editera”; huvudmenyerna är ”Arkiv” och ”Redigera”. Tekniska/identiska termer som `Diameter`, `Perimeter`, `filament`, `Gyroid`, `Arachne`, `SSID`, `Status:` och `Expert` bedömdes i sammanhang och är svenska facktermer, egennamn eller standardbeteckningar. Helgranskningsfilen dokumenterar dessa bedömningar.


Källkodskontrollen rättade också böjningen i varningen om rensningstornet och icke-lösliga stöd. `Print.cpp` kontrollerar flera stödstrukturer, så texten använder nu svensk plural: ”olösliga stöd … om de skrivs ut”. Ändringen finns i huvud-PO:n och i `sv-wipe-tower-non-soluble-supports-review.po`.

Synkrapporten för ändringen av stödpluralen finns i `review-copy-sync-2026-12-08-support-plural.json`. Helkatalogsgranskningsfilen omfattar även den korrigerade posten.

En andra konkret rättning bytte inställningsetiketten `Minimal` till `Lägsta`. I `PrintConfig.cpp` används den endast för `chamber_minimal_temperature`; hela etiketten är ”Lägsta kammartemperatur”. Termen dokumenterades i `prusaslicer-terminology.csv` och synkades till reviewkopiorna. Se `sv-chamber-minimum-label-review.po` och `review-copy-sync-2026-12-08-minimal-label.json`.

Pluralvarningarna `same-plurals` för ”förbindare” är korrekta på svenska eftersom singular och plural har samma form. Hunspell kördes på 4 161 översatta strängar. En första genomgång av de vanligaste träffarna omfattade godkända facktermer, produktnamn, filformat, G-kod, platshållare och sammansättningar; fortsatt manuell granskning pågår. Bedömningarna finns i `sv-plural-and-spellcheck-review.po`.

Konsistensvarningen om ”Upload has failed…” verifierades mot OctoPrint.cpp och PrusaConnect.cpp. Koden sammanfogar felrader direkt efter den översatta texten; PrusaConnect-källan har avslutande blanktecken, medan OctoPrint inte har det. Skillnaden är avsiktlig och båda översättningarna bevarar sammanfogningen. Dokumenterat i `sv-full-catalog-audit-review.po`.

## Granskning 2026-12-08: uttryck för detect

Svlang flaggade verbet ”identifiera”. Källtext och anropssammanhang granskades: två poster använder engelska *detect* och ändrades till ”upptäcka”. ”Skrivaren identifierar sig som” behölls eftersom källan säger ”Printer reported” och användningen är korrekt svenska. Se `sv-identifiera-source-review.po`. Huvudkatalogen har 4 120 aktiva poster, 0 tomma översättningar, 0 fuzzy och `msgfmt --check-format` passerar. l10n-lint gav 0 fel och 229 varningar; 227 gäller formatplatshållare av typen `%1%`. svlang gav naturlighetspoängen 9,2/10 och 0 anglicismer. Hunspell flaggade endast produktnamnet PrusaSlicer i de två ändrade meningarna. Hela arkivets lintkörning omfattar nu 209 PO-filer och 12 787 poster, 0 fel och 530 varningar.

## wxWidgets: fontfamiljer och tangentbordsnamn

Källjämförelsen mot wxWidgets-commit 5462e7d7cfac645926188443e842171e107b312c, som PrusaSlicer 2.9.7 hämtar, visade fyra ofullständigt översatta etiketter. Roman, Swiss och Modern betecknar typsnittsfamiljer: källan definierar dem som serif, sans-serif respektive fast teckenbredd. De heter nu Antikva, Linjär och Fast teckenbredd. Tangentbordsnamnet Decimal blev Decimaltecken. Se sv-wx-catalog-review.po. Granskningen bekräftade även att ett enstaka blanksteg är en avsiktlig layoutetikett, att blanksteget före strikethrough behövs i en sammansatt text och att Num . är en tangents namn.

l10n-lint på wxWidgets-katalogen gav 0 fel och 2 varningar; båda härrör från punkteringsregler på tangenten Num . och kräver ingen ändring. svlang gav 10/10 och 0 anglicismer; den enda stavningsmarkeringen är exempeltexten xxxx.
Den nyinstallerade `PrusaSlicer.mo` och separata wxWidgets-katalogen `wx_locale/sv.mo` har kontrollerats mot PO-filerna: 6 066 respektive 2 035 katalogposter matchar utan avvikelser efter kontextkompletteringen.

## wxWidgets: systemtermer och felmeddelanden

Ytterligare källgranskning hittade engelska eller missvisande systemtermer. Flera POSIX-meddelanden kallade en fildeskriptor för en identifierare; de använder nu den etablerade termen fildeskriptor. Windows-meddelandet använder nu formaterat redigeringsfält och textfält. config file och map file blev konfigurationsfil respektive mappningsfil, och maximumhöjd rättades till maximal höjd. Terminologin finns i prusaslicer-terminology.csv och fynden i sv-wx-catalog-review.po.

Den första katalogkontrollen omfattade 1 891 aktiva wxWidgets-poster. Efter tillägget av 144 kontextbundna poster omfattar katalogen 2 035; inga tomma singularöversättningar, ofullständiga pluralformer eller fuzzy-poster återstår. Ett fält med ett blanksteg används avsiktligt som dialogmellanrum. Pluralöversättningen av byte-dataenheten är byte i både singular och plural enligt SAOL.


## wxWidgets: byteordning i kodningslistan

Fyra etiketter för UTF-16BE/LE och UTF-32BE/LE innehöll fortfarande engelska uttryck för byteordning. Källan i `src/common/fmapbase.cpp` bekräftar att de är filkodningar. De använder nu **rak byteordning** respektive **omvänd byteordning**, medan standardkoderna UTF-16BE/LE och UTF-32BE/LE behålls. Termerna är dokumenterade i `prusaslicer-terminology.csv` och samtliga fyra poster finns i `sv-wx-catalog-review.po`. Källa till svensk term: [Lotssons ordbok, byteordning](https://folkets-lexikon.csc.kth.se/Lotsson/ord/byteordning.html). Antalet källverifierade översättningsändringar i denna granskning är nu 33.

Lokal omkompilering och installation verifierades efter ändringen: huvud-MO:n innehåller 6 066 poster och wx-MO:n 2 035. Samtliga översättningar i PO-filerna matchar respektive installerad MO; mismatch 0. `msgfmt --check-format` passerar för huvud-PO:n, wx-katalogen och gransknings-PO:n. l10n-lint: wx 0 fel/5 varningar, huvud-PO 0 fel/229 varningar. svlang hittar 0 anglicismer i wx-katalogen och de fyra nya etikettsträngarna får inga språkproblem. Säkerhetskopior av de tidigare installerade MO-filerna finns med suffixet `before-endian-2026-12-08`. Starta om PrusaSlicer för att läsa katalogerna.


## wxWidgets: synk av granskningskopia och kantlinjestil

En jämförelse mellan gransknings-PO:n och den kompletta wxWidgets-katalogen hittade 25 granskningsposter med äldre svenska förslag. De synkroniserades mot den slutliga katalogen så att exempelvis termerna fildeskriptor, konfigurationsfil och mappningsfil nu stämmer överens i båda filerna. Källkoden visar dessutom att `Solid` är ett val av kantlinjestil intill `Dotted` och `Dashed`; etiketten är nu **Heldragen**. Granskningsanteckningen och terminologilistan är uppdaterade. Antalet källverifierade översättningsändringar är nu 34.

Efter tillägget av kantlinjestilen byggdes sammanslagningen om utan obsolete-poster från huvudkatalogen. Detta behövdes eftersom en äldre obsolete-post för `Solid` annars skymde den aktiva wxWidgets-översättningen. Obsolete-poster i käll-PO-filerna ändrades inte. Den sammanfogade MO:n innehåller nu 6 066 poster och `Solid` visas som **Heldragen** även via huvudkatalogen.


## wxWidgets: kontextbundna källsträngar

Källjämförelsen mot wxWidgets-commit `5462e7d7cfac645926188443e842171e107b312c` hittade 144 poster med `msgctxt`, framför allt tangentnamn, macOS-menyer och systempekare. Den tidigare svenska PO:n saknade samtliga kontexter. wxWidgets slår upp översättningar med både kontext och källtext, så kontextfria poster kunde inte täcka dessa användningar. Alla 144 finns nu som separata, kontextbundna svenska poster i wx-PO:n och granskningskopian. Exempel: `Hand` under `system cursor name` är **Handpekare**, och tangentbordsnamn återanvänder bara befintliga översättningar när betydelsen passar. De obsolete posterna ändrades inte. Formatkontroll passerar; wx PO har 2 035 aktiva poster, 0 fuzzy och 0 tomma; l10n-lint ger 0 fel och 5 varningar. Fyra varningar gäller punkten i tangenten `Num .`, och en gäller det avsiktliga mellanslagsprefixet `Num ` som wxWidgets fogar ihop med en siffra. Hunspell godkänner de nya orden och svlang hittar 0 anglicismer. Den kompletta sammanfogade MO:n innehåller 6 066 poster.

Den senaste fulla lintkörningen omfattade 210 PO-filer och 19 146 aktiva poster med 0 fel och 770 varningar. Den historiska ofärdiga wx-PO:n `wx-locale-sv-before-review.po` undantogs.


## Källkodskontroll: engelska huvudmenyn

I PrusaSlicer 2.9.7 skapas huvudmenyns etiketter (`&File`, `&Edit`, `&Window`, `&View`, `&Configuration`, `&Help`) med `_L(...)` i `MainFrame.cpp`. `I18N.hpp` skickar `_L` till wxWidgets gettext. Vid start laddar `GUI_App.cpp` applikationskatalogen `SLIC3R_APP_KEY`; CMake sammanfogar wxWidgets-PO:n och PrusaSlicer-PO:n till den katalogen.

Den installerade Flatpak-katalogen innehåller samtliga svenska menyöversättningar. Den aktiva `localization/sv/PrusaSlicer.mo` har 6 066 poster och dess SHA-256 är identisk med en ny `msgfmt --check-format`-kompilering av den sammanslagna PO:n. Den separata wx-katalogen har 2 035 poster och matchar också sin PO byte för byte. Inställningen anger `translation_language = sv_SE`; Flatpak-överskrivningarna anger `LANGUAGE=sv_SE:sv` och `LC_ALL=sv_SE.UTF-8`. Detta använder svenska `sv`-katalogen med svensk regional locale.

PrusaSlicer kördes inte under kontrollen. Ett försök att starta ett huvudlöst kommando i Flatpak stoppades av miljöns fel vid BPF-export (`System failure beyond the control of libseccomp`). Därför kunde den rapporterade engelska menyn inte reproduceras i en färsk process. Ingen upstream-felrapport skickades: källkoden och installerade kataloger innehåller korrekta svenska etiketter och inget verifierat kod- eller översättningsfel återstår att rapportera. Om menyn fortfarande visas på engelska efter en ny start behöver den körande processens språkval och katalogladdning felsökas som ett runtime-fel. Se `sv-main-menu-source-runtime-review-2026-12-08.json`.


### Ytterligare Flatpak-startkontroll

I Flatpak körs `entrypoint --help` med `LANG=sv_SE.UTF-8`, `LANGUAGE=sv_SE:sv` och `LC_ALL=sv_SE.UTF-8`. Kommandot visar PrusaSlicer-hjälpen utan locale-varning; `locale charmap` ger UTF-8, och det installerade GNOME Platform 50-locale-tillägget innehåller `sv_SE` och `sv_SE.utf8`. Flathubs startskript jämför språksträngen exakt med `locale -a` bara om PrusaSlicer först skriver ut ett särskilt locale-fel. Det felet uppstod inte, så fallbacken till `en_US.UTF-8` aktiverades inte vid kontrollen. Den headless-starten gav däremot ett separat GTK-temainställningsfel från `uses-dark-theme.py`; inget GUI öppnades. Menyns utseende är därför fortfarande inte visuellt verifierat i en aktiv session, och ingen upstream-felrapport har skickats. Se `sv-main-menu-source-runtime-review-2026-12-08.json`.


En ny start av den installerade Flatpak-appen bekräftade begränsningen: körmiljön saknar `DISPLAY`, och appens Flatpak-kontext deklarerar bara X11. Startskriptet avslutade därför med CLI-hjälp i stället för att öppna ett fönster. Menyn kan inte visuellt verifieras från den här körmiljön.


## Lokal återkontroll 2026-12-09

En ny kontroll av användarens installerade Flatpak (`com.prusa3d.PrusaSlicer` 2.9.7, deployment `22caa5995fef8170cbed1d404f993996e5552e47159391666a7b096a85d8f641`) bekräftade `translation_language = sv_SE`. Inne i Flatpak-sandlådan rapporteras `LANG=sv_SE.UTF-8`, `LANGUAGE=sv_SE:sv` och `LC_ALL=sv_SE.UTF-8`; både huvudkatalogen och wxWidgets-katalogen är läsbara. SHA-256 för huvudkatalogen är fortfarande identisk med den arkiverade och nykompilerade filen. `msgunfmt` bekräftar bland annat `&File` → `&Arkiv` och `&Edit` → `&Redigera`.

Ingen PrusaSlicer-process kördes under kontrollen och sandlådan saknar både `DISPLAY` och `WAYLAND_DISPLAY`, så menyutseendet kunde inte verifieras visuellt. Den befintliga källkodsrapporten om `filename` i arkivförhandsvisningen är separat; den engelska huvudmenyn kan inte rapporteras som upstream-fel förrän den går att reproducera med en aktiv GUI. Maskinläsbara detaljer finns i `sv-main-menu-source-runtime-review-2026-12-08.json`.


## Upstreamrapport 2026-12-09

Den användarrapporterade skillnaden mellan svenskt konfigurationsflöde och engelsk huvudmeny rapporterades i [PrusaSlicer issue #16429](https://github.com/prusa3d/PrusaSlicer/issues/16429). Rapporten beskriver de verifierade språk- och kataloginställningarna samt skiljer dem från det visuella beteende som inte kunde kontrolleras i en aktiv GUI-session här. Den gäller huvudmenyns språkval/runtime; den separata issue [#16425](https://github.com/prusa3d/PrusaSlicer/issues/16425) gäller den hårdkodade rubriken `filename` i arkivförhandsvisningen.


## Färsk GUI-kontroll i Xvfb 2026-12-09

PrusaSlicer 2.9.7 startades i en isolerad Xvfb-session med nätverket avstängt. Huvudmenyn visades på svenska: **Arkiv, Redigera, Fönster, Visa, Konfiguration, Hjälp**. Den fullständiga skärmbilden finns i [`sv-main-menu-xvfb-2026-12-09.png`](sv-main-menu-xvfb-2026-12-09.png). Programmet visade även ett fel om att hämta onlineprofiler, förväntat när nätverket var avstängt. Den engelska huvudmenyn kunde inte reproduceras i en färsk process. Resultatet har lagts till som kommentar i [issue #16429](https://github.com/prusa3d/PrusaSlicer/issues/16429), som lämnas öppen tills beteendet kontrollerats i den vanliga skrivbordssessionen.
