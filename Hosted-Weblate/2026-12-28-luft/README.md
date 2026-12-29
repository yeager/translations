# Luft – svenska

Källkod [Lantharos/Luft](https://github.com/Lantharos/Luft), revision 8f8003c74176ba182f045b71d187eccc0b66a580.

Network Sign-In har fyra översättningar sparade och verifierade i Babblebird. Terminal har 69 manuellt översatta Fluent-poster i reviewed/. Åtta av dessa har även sparats i Babblebird. Focus har 34 lokalt granskade poster. Keystrokes, Now Playing och Visualizer har ytterligare 96 lokalt granskade poster. Ytterligare verifierade poster redovisas i live-verified.tsv.

terminal.tsv och terminal-desktop.tsv innehåller radgranskningen. build-terminal.py bygger filerna från original/. check-fluent.py kontrollerar syntax, nycklar, variabler, termer, attribut och pluralgrenar och kör l10n-lint, msgfmt, svlang och hunspell. Swedish FOSS Terminology-matchningar finns i terminology-matches.tsv. Lufts egen svenska ordlista och stilguide används som främsta referens. Svlang kan ge utslag för korta etiketter och namn. Rapporternas gzip-filer finns i qa/terminal/ och qa/focus/. Kör check-fluent.py med terminal, focus, keystrokes, now-playing eller visualizer som argument för respektive katalog. Övriga rapporter finns i qa/ med motsvarande namn.

Originalfilerna kommer från källkoden. Kommentarerna i Fluent-filerna är kvar på engelska.

## Kompletteringar från källkoden

Tjugoen filer har kompletterats med 246 saknade poster, inklusive filer som saknade svenska helt. Två formuleringar i Meet Luft har också justerats. supplements/manifest.json kopplar arbetsfilerna till deras ursprungliga sökvägar. Övriga befintliga svenska poster har behållits och kontrollerats strukturellt. De har inte genomgått en ny fullständig språkgranskning. build-supplements.py återskapar filerna från baseline och additions. Kontrollerna finns i qa/supplements/. Kompletteringarna har ännu inte sparats i Babblebird.

## Återanvändning och terminologi

reference/ innehåller Lufts svenska TBX och stilguider. terminology.tsv bygger på TBX samt lokala tillägg. Lintervarningar om identiska namn och böjningsformer behöver bedömas i sitt sammanhang. Matchningar mot Swedish FOSS Terminology finns i terminology-matches.tsv.

find-reuse.py hittar exakta källträffar i svenska kataloger. Samtliga 804 kandidater i reuse-candidates.jsonl hör nu till filer som omfattas av supplements/manifest.json. De äldre utkasten har ersatts av de fullständiga katalogerna i reviewed/. Tomma reuse-draft-rapporter utgör ingen språkgranskning. Källfiler och Babblebird kan skilja sig åt.

Rovers huvudsakliga katalog har 332 manuellt granskade poster. work/rover/ innehåller radgranskningen och en separat kontroll av variabler och pluralgrenar. Rovers dialogkatalog med 260 poster och skrivbordskatalog med 131 poster har också granskats. work/rover-dialogs/ innehåller radgranskningen.

Schelf core (87 poster) och huvudkatalogen (210 poster) har också granskats. Radgranskningen finns i work/schelf-core/ och work/schelf/.

Schelf Install (65 poster) och Pages (260 poster) har också granskats. Se work/schelf-install/ och work/schelf-pages/.

Schelf Developer (272 poster) har också granskats. Se work/schelf-developer/.

Schelf CLI har 289 manuellt granskade poster. Se work/schelf-cli/. Märkning för färg och fetstil har jämförts med källan.

Personalisering har kompletterats med 296 poster och fyra befintliga formuleringar har korrigerats. Schelf och nya poster följer Lufts term notis. Övriga befintliga poster är strukturellt kontrollerade.

Skyddsinställningar har kompletterats med 213 svenska poster, inklusive säker start, USB, fjärrinloggning och krypterade konton. Befintliga 236 poster har kontrollerats strukturellt. Se work/protection/.

Mailmans katalog har 200 nya svenska poster, inklusive läsvy, skräppost, avsändargranskning och kortkommandon. Se work/mailman/.

Diskar har 270 nya svenska poster för bland annat partitioner, diskavbildningar och kryptering. Se work/disks/.

Barometer har 264 nya svenska poster för processer och maskinvarustatistik. Se work/barometer/.

Convertible har 186 nya svenska poster för konvertering och redigering. Se work/convertible/.

Tangentbord har 163 nya svenska poster, inklusive namn på döda tangenter och inmatningsmetoder. Se work/keyboards/.

Fyra Schelf CLI-texter har sparats i Babblebird och verifierats efter att sidan öppnats på nytt med filtret All. Se live-verified.tsv. Detta bekräftar sparandet i Babblebird, inte att uppströmskoden har uppdaterats.

Heft har 345 nya svenska poster för anteckningar, pennverktyg och inspelningar. Se work/heft/.

Easel har 390 nya svenska poster för bildredigering, lager och arbetsytor. Se work/easel/.

Phosphor har 175 nya svenska poster för skärm- och fönstereffekter. Se work/phosphor/.

Magpie har 156 nya svenska poster för bildvisning, media, dokument och teckensnitt. Se work/magpie/.

Enhetsinställningarna har kompletterats med 155 poster för ljud, pennor och skrivare. De 329 befintliga posterna har kontrollerats strukturellt. Se work/devices/.

Systeminställningarna har kompletterats med 155 poster för konton, uppdateringar och kalendrar. De 297 befintliga posterna har kontrollerats strukturellt. Se work/system/.

Draft (129), Diskars systemhantering (116) och Flatbed (116) har kompletterats. Se work/draft/, work/disk-systems/ och work/flatbed/.

Installationen har kompletterats med 105 poster och Terrarium med 98. Se work/setup/ och work/terrarium/.

Anslutningar har kompletterats med 87 poster. Två WireGuard-poster fick dessutom saknade beskrivningsattribut. Se work/connections/.

Mailmans inställningar, skrivfönster och skrivbordsmeddelanden har kompletterats. Detsamma gäller organisationens policytexter, diskredigeraren, programvarufel, konton, skrivbordets inställningar, webbgränssnittet och återstående mindre källfiler. Tidigare granskade terminal- och tilläggsfiler ingår nu också i manifestet.

Manifestet täcker samtliga källfiler med saknade svenska nycklar i den granskade källkodsrevisionen. Befintliga översättningar har jämförts radvis med engelskan. Förslagen har ännu inte masspublicerats på Babblebird. Se live-verified.tsv för de få poster som verifierats på webbplatsen.

En direkt användbar patch för 77 källfiler finns i luft-sv.patch. Den har kontrollerats med git apply --check mot 8f8003c74176ba182f045b71d187eccc0b66a580. export-patch.py skapar om patchen från de granskade katalogerna. Den är inte inskickad till Lufts källkodsförråd.

Terrarium-poster har sparats och verifierats i Babblebird. Sidans källtexter kan skilja sig från källkodsrevisionen. Kontrollera därför källtext och sökväg för varje post före publicering.

Alla 78 engelska Fluent-filer i källrevisionen ingår nu i kontrollen, totalt 9 368 poster. Källrevisionens HEAD verifierades mot GitHub. Granskningen av befintlig svenska hittade två attributavvikelser i WireGuard, redan korrigerade, och fyra texter där hänvisningen till NVIDIA hade fallit bort eller ändrats. Dessa har korrigerats. Enterprise för nätverkssäkerhet har återgetts som Företag. Se work/system/corrections.ftl och work/connections/corrections.ftl.

audit-source.py redovisar ursprungliga källfilers saknade nycklar, identiska texter och strukturella avvikelser i qa/source-audit/. Identiska texter kan vara korrekta namn, tangentbeteckningar eller tekniska termer. qa/manual-review.tsv redovisar jämförelsen av samtliga 2 461 befintliga poster. Kontrollen av svensk FOSS-terminologi använder även den installerade termbanken swedish-foss-terminology. Se check-foss-terms.py och qa/foss-terms/. Hunspell kördes med sv_SE. Lint- och svlang-varningar kräver fortsatt bedömning.

Vid jämförelse av befintliga anslutningstexter förtydligades OWE till Förbättrat öppet nätverk. Mailmans inställningar använder nu Avsändargranskning och Grupper, i enlighet med övriga Mailman-texter.

Den manuella jämförelsen rättade bland annat saknad krypteringsvarning i installationsprogrammet, felaktiga TPM-uppgifter på webbplatsen, ljud under samtal och en saknad kodvarning i Meet Luft. semantic-risk.py listar möjliga negationsavvikelser för kontroll. Verktyget hittar även korrekta omskrivningar. Ytterligare 44 Terrarium-poster har sparats och verifierats i Babblebird.

Ytterligare 34 Focus-poster har sparats och verifierats i Babblebird. Komplexa former finns i live-focus-forms.json. Webbplatsens texter har kontrollerats efter sparning.

Keystrokes samtliga 40 poster har sparats och verifierats i Babblebird. Vyn To do var tom efter sparningen.

Now Playing: samtliga 30 poster har sparats. Efter omladdning var To do tom.

Visualizer: alla 26 poster inklusive tre beskrivningsattribut sparades och arbetslistan var tom efter omladdning.

Paketorganisation: 15 poster sparade och verifierade med tom arbetslista i Babblebird.

Web organization: samtliga 76 poster inklusive pluralformer sparades. To do var tom efter omladdning. Pluralformer finns i live-web-organization-forms.json.

Strays: 59 poster sparades och arbetslistan var tom efter omladdning. Pluralformer finns i live-strays-forms.json.

Webbplatsens 60 saknade poster har sparats i Babblebird. To do var tom efter omladdning. Den driftsatta sidan https://luft.computer/sv innehöll fortfarande engelsk text om Start vid kontrollen. Driftsättning är inte verifierad.

Terminal: 61 tidigare saknade poster sparades i Babblebird. To do var tom efter omladdning. Pluralformer finns i live-terminal-forms.json.

Soundboard: 84 poster sparades och arbetslistan var tom efter omladdning. Pluralformer finns i live-soundboard-forms.json.

Phosphor: 56 poster skickades via gränssnittet före ett serverfel (HTTP 500). Beständig sparning kunde inte verifieras efter omladdning. Kontrollera dessa innan fortsatt publicering. Alla 175 poster finns i den lokala katalogen.

Samtliga 9 368 poster ingår i den lokala strukturkontrollen. l10n-lint och svlang rapporterar varningar. Hunspell, msgfmt och konsistenskontrollen avslutades utan fel. Den installerade termbanken och Lufts TBX används för terminologikontrollen.

Ny kontroll av https://luft.computer/sv den 2026-12-28 visar svenska på stora delar av sidan. Start-rubriken och dess beskrivning visas fortfarande på engelska. Fullständig driftsättning är därför inte verifierad.

Manuell extrakontroll av Meet Luft rättade två upprepningar av produktnamnet i installationsbekräftelsen. Rättningarna finns i den lokala patchen och är ännu inte verifierade i Babblebird.

Källrevision 8f8003c74176ba182f045b71d187eccc0b66a580 innehåller ytterligare en engelsk nyckel för frost i appar. Den har översatts och lagts till i patchen.

Phosphor har fått en extra kontextgranskning mot tilläggets inställningar och bildfilter. Bland annat förtydligades helskärmsval, skuggor och CRT-masker. Ändringarna är lokala tills Babblebird kan verifieras.

Stavningskontrollens 874 träffar (407 unika) omfattar även namn och tekniska termer. Kontextgranskning rättade bland annat pekskärmsfältet, musstyrning och avregistrering. Se corrections.ftl i devices och personalization samt additions.ftl i mailman.

Webbplatsens texter har jämförts med engelskan igen. Formuleringar om uppdateringar, öppningsdialoger och TPM har förtydligats i home-web/corrections.ftl. De senaste rättningarna är inte verifierade i Babblebird.

En jämförelse av tal och textlängder ledde till att obelagda tillägg om säkerhetsnycklarnas tidsgräns och kontoinloggning togs bort. Meet Lufts krypteringsråd anpassades också till källtexten.

## Terminologi och översättningsminne

check-foss-terms.py jämför alla 9 368 poster med /usr/share/swedish-foss-terminology/termbank-flat.csv. Rapporten innehåller möjliga avvikelser vid konfidens minst 0,9. Exakta ordsekvenser kan missa böjningar och fel betydelse kan förekomma. Bankens SHA-256 finns i qa/foss-terms/summary.json.

check-swedish-tm.py jämför bokstavliga källtexter med de 15 installerade TMX-filerna i /usr/share/swedish-tm. 907 poster hade minst en exakt engelsk träff. Förslag från andra projekt kräver kontextgranskning. Se qa/swedish-tm/.

Vid jämförelsen förtydligades Barometers minnesvisning och kontextväxlingar. Publik nyckel används konsekvent i nätverks- och säkerhetsinställningarna. Senaste ändringar finns i den lokala patchen och är inte verifierade i Babblebird.

Översättningsminnet och källkoden användes också för att kontrollera Mailmans utfällning och konsekvent benämning av Secure Boot. Grammatik och benämningar har anpassats i installations- och säkerhetstexterna.

check-markup.py verifierar HTML-taggar, namngivna element och länkmål för samtliga 9 368 poster. 13 poster innehåller taggar och inga skillnader hittades. Se qa/markup/.

Ytterligare svlang-kontroller kördes med skrivregler inklusive interpunktion och med svengelska. De två träffarna gäller en filsökväg och en GitHub-adress. Se check-svlang-rules.py och qa/svlang-rules/ för radkopplingar.

Patchen har applicerats i en separat arbetskopia. Lufts egen i18n-lint passerade med Bun 1.5.0, och alla 78 kataloger jämfördes byte för byte. Runtime-testet provade 20 052 formateringar, inklusive direkt variabelstyrda väljare. Inga formateringsfel uppstod. Se qa/native/ och check-fluent-runtime.mjs. Testet täcker inte alla möjliga väljare och argument.

Integritetssidan har granskats mot den engelska texten. Konton, Google Drive, serverkontakter och besöksanalys förtydligades. Lufts egen lint och runtime-test kördes på nytt för den aktuella patchen.

Installationsguidens 275 poster har jämförts radvis med engelskan. Flera tillagda påståenden och otydliga formuleringar togs bort eller förtydligades. Se setup/additions.ftl och setup/corrections.ftl.

Installationsprogrammets 56 poster jämfördes med källkoden. Fel om systemversioner och säkerhetsetiketter förtydligades. Nya patchen klarade Lufts egen lint och runtime-test.

Skyddsinställningarnas 449 poster har jämförts radvis med engelskan. Bland annat förtydligades återställningsnycklar, USB-regler, kryptering och fjärrinloggning. Lufts egen lint och runtime-test passerade för den nya patchen.

Diskarnas 270 poster har jämförts radvis. Partitionstyper och texter om lösenfraser och automatisk upplåsning förtydligades. Lufts egen lint och runtime-test passerade för den nya patchen.

Kontokatalogen med 60 poster granskades mot engelskan. Instruktionen för Avancerat dataskydd förtydligades med stöd av [Apples svenska iCloud-handbok](https://support.apple.com/sv-se/guide/icloud/mmc8a8e49dbd/icloud).

Meet Lufts 256 poster jämfördes radvis. Formuleringar om diskutrymme, strömförsörjning och USB-minnen förtydligades. Lufts egen lint och runtime-test passerade för den aktuella patchen.

Systeminställningarnas 452 poster granskades mot engelskan. Bland annat förtydligades smartkort, språkinställningar och appbehörigheter. Lufts egen lint och runtime-test passerade för den aktuella patchen.

Nätverks- och Bluetooth-inställningarnas 323 poster granskades mot engelskan. Bland annat rättades formuleringar om nycklar, parkoppling och anslutningar.

Rovers 332 poster jämfördes radvis med engelskan. Bland annat förtydligades filbehörigheter, Git-åtgärder och ersättning av filer.

Programvarutjänstens 63 poster jämfördes med engelskan. Felmeddelanden om installation och sandlådans mappar förtydligades.

Enhetsinställningarnas 330 poster jämfördes med engelskan. Bland annat rättades en stavning i inloggningsljud och texten om egna ljudfiler förtydligades.

Personaliserings- och tillgänglighetsinställningarnas 140 poster jämfördes med engelskan. Överflödig text togs bort och benämningen på utvecklarverktyg böjdes konsekvent.

Meet Lufts skrivbordsgränssnitt med 217 poster jämfördes med engelskan. Bland annat rättades beskrivningen av EFI-systempartitionen och felmeddelanden om USB-minnen.

Inställningars skrivbordsgränssnitt med 218 poster jämfördes med engelskan. Kortkommandon, ljudfiler och pekarteman förtydligades.

Webbgränssnittets 69 poster och organisationsvyns 76 poster jämfördes med engelskan. Bakgrundsbild och återställning av kiosken förtydligades.

Säsongsposten part med beskrivning sparades i Babblebird. Efter omladdning var listan över återstående säsongsposter tom.

Soundscapes två återstående poster sparades i Babblebird. Efter omladdning var listan över återstående poster tom. De exakta liveformuleringarna finns i live-verified.tsv.

Settings (settings-2) har fått sina 19 saknade poster sparade i Babblebird. Efter omladdning var kön tom. Exakta formuleringar finns i live-verified.tsv.

Meet Lufts 22 återstående poster sparades i Babblebird med de lokalt granskade formuleringarna. Efter omladdning var att-göra-listan tom. Se live-verified.tsv.

Anslutningsvyns återstående svenska poster sparades i Babblebird. Efter omladdning var att-göra-listan tom. Exakta liveformuleringar finns i live-verified.tsv. Uttrycket ”i förväg delad nyckel” förtydligades i den lokala patchen. Samtliga lokala kontroller och Lufts egen lint kördes om.

Terrariums 56 återstående poster sparades i Babblebird. Efter omladdning var kön tom. De verifierade formuleringarna finns i live-verified.tsv.

Convertibles 208 tidigare saknade poster sparades i Babblebird. Efter omladdning var To do tom. Pluralformer ingick. Se live-verified.tsv. Detta verifierar Babblebird, inte driftsättningen på luft.computer.

Inställningarnas 71 saknade poster sparades i Babblebird, inklusive sökord för sidnamn. Arbetskön var tom efter omladdning. Se live-verified.tsv. Skärmväxling och Starts sökord har också förtydligats lokalt.

Drafts 138 saknade poster sparades i Babblebird. Den sista posten visade användare och tid för ändringen efter sparning. Se live-verified.tsv. Arbetskön har inte verifierats genom separat omladdning.

Skrivbordsportalernas konto- och systemtexter har jämförts med engelskan. Förtydliganden är lokala och ingår i patchen. Endast notification-open sparades här i Babblebird.

Roof har hämtats vid revision 8b44253201d4cbc6ddfe7d47952d912957595a11. Aktivitetsfält, Start, skal och växlarvyer har fått 262 lokala översättningar i linked-roof/roof-sv.patch. De är ännu inte inskickade.

Roof-granskningen omfattar 751 saknade poster i Lufts länkade filer och ytterligare 15 i Roofs tandem.ftl. Patch och granskningsrapporter finns i linked-roof/. Ändringarna är ännu inte inskickade.

Phosphor har fått 125 lokalt granskade tillägg utifrån Babblebirds aktuella läs-API. De 50 befintliga posterna har bevarats. Tilläggen är ännu inte sparade i Babblebird.

Läs-API:t inventerades för samtliga 43 områden. Kör audit-babblebird.py följt av compare-babblebird.py för en ny jämförelse. Rapporter finns i qa/babblebird/. Lokala förslag och livevärden kan skilja sig även när båda är giltiga.

Flatbeds 116 poster har jämförts rad för rad med engelskan. Bland annat förtydligades textigenkänningens språk och skanningsläget. Se qa/manual-review.tsv. Översättningarna är fortfarande lokala.

Hefts 345 poster har jämförts med engelskan. Transkription skiljs nu från utskrift, och penna och verktygsfält har förtydligats. Se qa/manual-review.tsv. Ändringarna är lokala.

Magpies 169 poster har jämförts rad för rad. Bland annat förtydligades spårupprepning och teckensnittsinställningar. Se qa/manual-review.tsv. Ändringarna är lokala.

Easels katalog har jämförts rad för rad. Blandningslägena Raster och Efterbelys med färg har justerats med stöd av [Adobes svenska dokumentation](https://helpx.adobe.com/se/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html). Se qa/manual-review.tsv. Ändringarna är lokala.

Mailmans huvudvy, skrivvy, inställningar och skrivbordstexter har jämförts med engelskan. Bland annat förtydligades avsändargranskning och meddelandehantering. Se qa/manual-review.tsv. Ändringarna är lokala.

Barometers katalog har jämförts rad för rad. Processrelationer, prioritet och löstagbara diskar har förtydligats. Se qa/manual-review.tsv. Ändringarna är lokala.

Keyboards texter har jämförts rad för rad, inklusive döda tangenter och inmatningsregler. Tangentnamn och instruktioner har förtydligats. Se qa/manual-review.tsv.

Disks, partitionsredigeraren och systemdialogerna har jämförts rad för rad. Storlekar, raderingsvarningar och namnet Disks har förtydligats. Se qa/manual-review.tsv. Ändringarna är lokala.

Convertibles 186 poster har jämförts rad för rad. Kodarstöd, filstorlek och hantering av text från höger till vänster har förtydligats. Se qa/manual-review.tsv. Ändringarna är lokala.

Konton och skrivbordsinställningar har jämförts rad för rad. Bland annat har appnamnet Disks och beskrivningarna av fönsterlayouter justerats. Se qa/manual-review.tsv. Ändringarna är lokala.

Systeminställningarnas återstående poster har jämförts med engelskan. Beskrivningar av nattliga byggen och ominstallationsliknande start har förtydligats. Se qa/manual-review.tsv.

Skyddsinställningarnas återstående poster har jämförts rad för rad, inklusive återställning, USB och fjärrinloggning. Se qa/manual-review.tsv.

Personaliseringens katalog har jämförts rad för rad, inklusive tillägg, teckensnitt, bakgrundsbilder och låsskärm. Se qa/manual-review.tsv. Ändringarna är lokala.

Enhetsinställningarna har jämförts rad för rad, inklusive pennor, skrivare och ljud. Se qa/manual-review.tsv. Ändringarna är lokala.

Anslutningsinställningarnas återstående poster har jämförts rad för rad, inklusive brandvägg och WireGuard. Se qa/manual-review.tsv. Ändringarna är lokala.

Installationsguidens återstående texter har jämförts rad för rad, inklusive återställning och säker start. Se qa/manual-review.tsv. Ändringarna är lokala.

De återstående gemensamma gränssnittstexterna har jämförts, inklusive säkerhetsnycklar och återställningsord. Se qa/manual-review.tsv. Ändringarna är lokala.

Programkatalogens texter har jämförts rad för rad, inklusive paketkällor och signaturer. Se qa/manual-review.tsv. Ändringarna är lokala.

Soundboards katalog har jämförts rad för rad, inklusive mikrofon och kortkommandon. Se qa/manual-review.tsv. Ändringarna är lokala.

Tre Phosphor-poster har sparats i Babblebird och verifierats via läs-API:t. Se live-verified.tsv. Övriga lokala tillägg väntar på publicering.

Drafts katalog har jämförts rad för rad, inklusive kodredigering och teckenkodningar. Se qa/manual-review.tsv. Ändringarna är lokala.

Drafts skrivbordsdialoger har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Strays texter har jämförts rad för rad, inklusive instruktionerna för pack.json. Se qa/manual-review.tsv. Ändringarna är lokala.

Terrariums katalog har jämförts rad för rad, inklusive maskininställningar och ögonblicksbilder. Se qa/manual-review.tsv. Ändringarna är lokala.

Varumärkessidans texter har jämförts, med tydligare skillnad mellan ordmärke och symbol. Se qa/manual-review.tsv. Ändringarna är lokala.

Integritetssidans texter har jämförts med källan, inklusive beskrivningen av Google-åtkomst. Se qa/manual-review.tsv. Ändringarna är lokala.

Organisationens policytexter på webbplatsen har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Disks skrivbordsdialoger har jämförts rad för rad, med rättat appnamn och partitionsbeskrivningar. Se qa/manual-review.tsv. Ändringarna är lokala.

Disks utrymmesvy har jämförts rad för rad, inklusive rensningsalternativen. Se qa/manual-review.tsv. Ändringarna är lokala.

Disks paketdialoger har jämförts rad för rad, inklusive varningar inför flytt och radering. Se qa/manual-review.tsv. Ändringarna är lokala.

Appnamnet Diskar har samordnats mellan katalogerna. Övriga språk i källkoden använder också lokaliserade namn för Disks.

Årstiders katalog har jämförts rad för rad, inklusive egna bilder och rörelseinställningar. Se qa/manual-review.tsv. Ändringarna är lokala.

Ljudlandskapskatalogen har jämförts rad för rad, inklusive sovtimer och uppspelning. Se qa/manual-review.tsv. Ändringarna är lokala.

Den nya liveinventeringen omfattar 43 områden och 10 383 poster. 6 451 saknar översättning i Babblebird. För alla dessa finns ett lokalt förslag med matchande källtext. 246 befintliga liveöversättningar skiljer sig från de lokala formuleringarna. Se qa/babblebird/live-local-differences.tsv innan något skrivs över.

audit-live-format.py jämför variabler, termer och attribut i liveöversättningarna. Två saknade WireGuard-beskrivningar rättades och verifierades via läs-API:t. Vid den efterföljande kontrollen hade inga av de 3 932 översatta posterna strukturskillnader enligt denna kontroll. Den kontrollerar inte betydelsen i varje formulering.

Portalernas gemensamma texter för utskrift och kortkommandon har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

De återstående startsidetexterna har jämförts med engelskan. Se qa/manual-review.tsv. Ändringarna är lokala.

Barometers skrivbordstexter har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Convertibles skrivbordsdialoger har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Easels skrivbordsdialoger har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Keyboards skrivbordstexter har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Magpies skrivbordsdialoger har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Soundboards skrivbordstexter har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Terrariums skrivbordstexter har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Teckensnitt används konsekvent i gränssnittstexterna. Synonymen typsnitt finns kvar bland sökorden i Inställningar.

Tjänsternas återstående aviseringar har jämförts rad för rad, inklusive fjärrinloggning och diskutrymme. Se qa/manual-review.tsv. Ändringarna är lokala.

Inställningsvyns återstående etiketter har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Installationsprogrammets återstående felmeddelanden har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Inställningssidornas återstående sökord har jämförts med engelskan. Se qa/manual-review.tsv. Ändringarna är lokala.

Inställningarnas startsida har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Nätverksinloggningens texter har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Sandlådans återstående behörighetstexter har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Organisationens fil- och policyfel har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Windows-relaterade systemaviseringar har jämförts rad för rad. Se qa/manual-review.tsv. Ändringarna är lokala.

Nedladdningens återstående kontrollsummetexter har jämförts med källan. Se qa/manual-review.tsv. Ändringarna är lokala.

Granskade Meet Lufts storleksändring och uppdateringstexter. Se qa/manual-review.tsv. Ändringarna är lokala.

Granskade versionskontroller för Meet Luft. Se qa/manual-review.tsv. Ändringarna är lokala.

Granskade återställningsnyckelns skriv- och spartexter för installationsskrivbordet. Se qa/manual-review.tsv. Ändringarna är lokala.

Granskade webbplatsens navigering. Länken Privacy leder till integritetspolicyn. Se qa/manual-review.tsv. Ändringarna är lokala.

Integritetstexterna och hårdvarusvaret har synkroniserats med de verifierade Babblebird-rättningarna. Se live-verified.tsv.

## Leveranskontroll

Den 29 december kontrollerades Babblebirds offentliga katalog mot huvudena för [Luft PR 22](https://github.com/Lantharos/Luft/pull/22) och [Roof PR 1](https://github.com/Lantharos/Roof/pull/1). Båda var öppna och omergade. Se qa/delivery/summary.json för revisioner och qa/delivery/messages.tsv för varje post. Jämförelsen gäller PR-grenarna. Den visar inte att ändringarna har levererats till huvudgrenen eller driftsatts.

Den publika svenska sidan på luft.computer/sv svarade med HTTP 200 men visade fortfarande bland annat den äldre texten ”Krypterat, utan att skriva”. Aktuella Babblebird-rättningar hade därmed ännu inte nått den sidan. Kör audit-delivery.py efter att ha hämtat aktuella PR-referenser och Babblebird-inventeringen.

Den 29 december verifierades ytterligare 70 nya översättningar i Babblebird. Tretton befintliga texter korrigerades för att bevara information om utloggning, omstart, kortkommandon och minneshantering. Ändringshistoriken finns i qa/babblebird/semantic-corrections.tsv. Offentliga data visar 6 234 saknade av 10 383 poster efter kontrollen. En ytterligare ändring av Terrariums text för val av skivavbildning noterades samtidigt.

Nio inställningsposter har därefter korrigerats och verifierats i Babblebird. De omfattar musstyrning med tangentbord, skärmens DDC/CI, Bluetooth och genomskinliga fönster. Källkoden användes för att kontrollera sammanhanget. Se qa/babblebird/semantic-corrections.tsv.

Ytterligare 29 texter för Easel, ljud och tilläggsbehörigheter har sparats och verifierats. Babblebird har nu 4 212 översatta poster och 6 171 saknade.

De senaste omgångarna omfattar nu 4 309 översatta poster i Babblebird. Av 10 383 återstår 6 074. De nya bildverktygen och inställningarna har verifierats strukturellt.

Fem ytterligare kataloger har fått 50 verifierade översättningar. Babblebird visar 4 359 översatta och 6 024 saknade poster.

En omgång med 62 poster i åtta kataloger har sparats och verifierats. Babblebird visar 4 421 översatta och 5 962 saknade poster. Inställningen för mjuka kanter används vid bildmarkering.

Ytterligare 64 poster i åtta kataloger har sparats och verifierats. Babblebird har 4 485 översatta och 5 898 saknade poster.

Ytterligare 65 nya översättningar verifierades i den offentliga katalogen. Babblebird visar 4 549 översatta och 5 834 saknade poster. Formen i Easel är en rektangel i källkoden.

Ytterligare 64 poster har översatts. Strömsparlägets beskrivning har korrigerats med stöd av schemat för glaseffekten. Babblebird visar 4 613 översatta och 5 770 saknade poster.

Ytterligare 60 nya översättningar verifierades i den offentliga katalogen. Babblebird visar 4 672 översatta och 5 711 saknade poster.

### Korrigering av leveransstatistiken

Inventeringen skiljer nu på översatt och markerad för granskning. Den senaste kontrollen omfattade 10 383 poster, varav 4 675 översatta, 57 markerade för granskning och 5 651 saknade. Tidigare totalsiffror för ifyllda poster kunde även omfatta granskningsmarkerade texter. Identiteten består av katalog, filsökväg och nyckel. Sex korta nyckelidentiteter förekommer i flera filer. Se qa/babblebird/message-identities.tsv och identity-summary.json. Äldre live-verified.tsv saknar filsökväg och fungerar som historiska anteckningar. För observerade statusändringar och lokala synkroniseringar, se review-transitions.tsv och local-sync.tsv.

Efter ytterligare granskning av installations-, skydds- och Meet Luft-texter visar inventeringen 4 689 översatta, 43 markerade för granskning och 5 651 saknade poster. Granskningsmarkerade texter kan inte godkännas direkt med den aktuella användarrollen. De ändrade texterna sparades som översatta och synkroniserades där den engelska källtexten matchar den låsta revisionen.

Ytterligare fem texter i Årstider och ljudlandskap har granskats och sparats. Inventeringen visar 4 694 översatta, 38 markerade för granskning och 5 651 saknade. Kontrollera identity-summary.json för den senaste statusen.

En ytterligare Heft-omgång har sparats och verifierats i Babblebirds offentliga katalog. Se qa/babblebird/heft-live-round.tsv för källtext, svensk text och status. Övriga Heft-poster återstår att leverera.

Ytterligare 102 Heft-poster har sparats och verifierats i Babblebirds offentliga katalog. Inventeringen visar 4 813 översatta, 38 markerade för granskning och 5 532 saknade poster. Den samlade Heft-listan finns i qa/babblebird/heft-live-round.tsv. sync-live-round.py jämför fil, nyckel och engelsk källtext innan den synkroniserar lokala kataloger. Ingen publicering i Lufts huvudgren har verifierats.

Sex nätverks- och säkerhetstexter har korrigerats och verifierats i Babblebird. Rutter i nätverksinställningarna benämns nu rutter. Meet Lufts kontroll anger Windows uttryckligen och installationsfelet beskriver säkerhetsetiketterna. Se qa/babblebird/network-security-live-round.tsv.

Hefts samtliga 345 poster har nu en svensk översättning i Babblebirds offentliga katalog. Den senaste inventeringen för hela Luft visar 5 039 översatta, 38 markerade för granskning och 5 306 saknade poster. Den senaste Heft-omgången finns i qa/babblebird/heft-live-round-4.tsv. Pluraler och nästlade val kontrollerades efter sparandet.

Flatbeds samtliga 116 poster har nu en svensk översättning i Babblebirds offentliga katalog. Den senaste inventeringen för hela Luft visar 5 155 översatta, 38 markerade för granskning och 5 190 saknade poster. Se qa/babblebird/flatbed-live-round.tsv och flatbed-final-round.tsv.

Magpies samtliga 169 poster har nu en svensk översättning i Babblebirds offentliga katalog. Den senaste inventeringen för hela Luft visar 5 274 översatta, 38 markerade för granskning och 5 071 saknade poster. Se qa/babblebird/magpie-live-round.tsv för den verifierade omgången. De nästlade pluralvalen kontrollerades efter sparandet.

Tolv ytterligare texter för integritet och kraschrapporter har sparats och verifierats i Babblebird. Inventeringen visar 5 286 översatta, 38 markerade för granskning och 5 059 saknade av 10 383 poster. Se qa/babblebird/protection-live-round.tsv.

Ytterligare 36 skyddsinställningar har sparats och verifierats. Inventeringen visar 5 322 översatta, 38 markerade för granskning och 5 023 saknade. Omgången om sammanlagt 48 poster finns i protection-live-round.tsv.

Ytterligare tolv säkerhetstexter har verifierats. Skyddsfilens samlade omgång omfattar nu 60 poster. Luft har 5 334 översatta, 38 granskningsmarkerade och 5 011 saknade poster. record-live-round.py registrerar ändringar med filsökväg och kontrollerar Fluent-syntax.

Den samlade omgången för skyddsinställningar omfattar nu 109 nya verifierade texter. Secure Boot-variabler, USB-pluraler och SSH-beskrivningen finns kvar i Babblebirds Fluent-data. Inventeringen visar 5 383 översatta, 38 granskningsmarkerade och 4 962 saknade poster.

Skyddsinställningarnas samtliga 449 poster har nu svensk text och ingen är granskningsmarkerad i Babblebirds offentliga data. 213 nya översättningar finns i protection-live-round.tsv och sex korrigerade granskningsposter i protection-review-transitions.tsv. Hela Luft har 5 495 översatta, 30 granskningsmarkerade och 4 858 saknade poster.

I snabbinställningar och aviseringar har 24 nya poster sparats och verifierats. Roof-synkroniseringen jämför fil och engelsk källtext före uppdatering. Se quick-notifications-live-round.tsv och dess roof-sync-fil. Totalt visar Babblebird 5 519 översatta, 30 granskningsmarkerade och 4 834 saknade poster.

En extra lokal språkgranskning av snabbinställningarna och aviseringarna rättade ”Visa i mappen”, terminologin för tröga tangenter och åtgärden för att stänga av ljudet. Roofs formatkontroll gav noll fel. l10n-lint rapporterade 47 varningar och svlang gav stilträffar som behöver kontextuell bedömning. Dessa tre lokala rättningar har inte verifierats i Babblebird.

En extra lokal granskning av Rover har rättat sju formuleringar, bland annat papperskorgens plats, säkerhetsnyckelns bekräftelse och avbrutna filoperationer. Se qa/rover-local-language-review.tsv. Ändringarna är lokala och har ännu inte sparats i Babblebird.

Rovers 699 saknade poster har jämförts med källtexten och den lokala svenskan i qa/rover-local-review.tsv. Alla engelska texter matchar den låsta källrevisionen. Tjugo lokala formuleringar har rättats, bland annat filägarskap, hårda länkar och pågående skrivningar. Se qa/rover-local-language-review.tsv. Ändringarna är ännu inte sparade i Babblebird.

### Schelf
Local source comparison and targeted Swedish wording corrections are recorded in `qa/schelf-local-language-review.tsv`. Live editor submission remains unverified.

### Diskar
464 källsträngar jämförda med lokalt original. Riktade språkändringar finns i `qa/disks-local-language-review.tsv`.

### Mailman
362 källsträngar jämförda med lokalt original. Riktade språkändringar finns i `qa/mailman-local-language-review.tsv`.

### Aktivitetsfältet och Start
262 källsträngar jämförda med Roof. Riktade språkändringar finns i `qa/taskbar-and-start-local-language-review.tsv`. Roof-patchen byggs separat i linked-roof.

### Easel
258 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/easel-local-language-review.tsv`.

### Barometer
211 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/barometer-local-language-review.tsv`.

### Utseendeinställningar
161 källsträngar jämförda med originalet. Mappnamn och intervallval korrigerades enligt källkoden. Se `qa/settings-look-and-feel-local-language-review.tsv`.

### Appförfrågningar
150 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/prompts-and-app-requests-local-language-review.tsv`.

### Skrivbordsinställningar och portaler
133 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/desktop-settings-and-portals-local-language-review.tsv`.

### Tangentbord
127 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/keyboards-local-language-review.tsv`.

### Installation och konfiguration
123 källsträngar jämförda med originalet. Förtydliganden om kryptering och nätverk finns i `qa/install-luft-and-setup-local-language-review.tsv`.

### Phosphor
122 källsträngar jämförda med originalet. Riktade korrigeringar finns i `qa/phosphor-local-language-review.tsv`.

### System och snabbinställningar
109 respektive 136 källsträngar jämförda. Korrigeringar av kalenderåtkomst, uppdateringskanal och överföringsstatus finns i qa/.

Fyra Phosphor-poster har sparats och verifierats i Babblebird. Se `qa/phosphor-live-verified.tsv`.

Phosphor: 14 poster verifierade i Babblebirds läsvy, inklusive beskrivningsattribut. Se qa/phosphor-live-verified.tsv.

Phosphor: samtliga 175 poster har nu översättningsstatus translated i Babblebirds läsvy. Se qa/phosphor-live-verified.tsv. Detta bekräftar sparande i Babblebird.

### Systemmeddelanden

Alla 136 strängar i system-notices rapporterades som översatta via Babblebird efter inskickning. De 94 tidigare saknade strängarna finns i qa/system-notices-live-verified.tsv. Några formuleringar korrigerades under språkgranskningen. Datumets tolv former fylldes i separat. Den ursprungliga källkontrollen i TSV-filen är en ögonblicksbild före inskickning.

### Inloggning och återställning

Alla 133 strängar i sign-in-lock-and-session rapporterades som översatta. Av 85 tidigare saknade strängar kontrollerades källkoppling lokalt och resultatet sparades i qa/sign-in-live-verified.tsv. Den ursprungliga disknyckeln förtydligades i filskyddsvarningen efter jämförelse med källan.

### Appverktyg

De 42 tidigare saknade strängarna och tre äldre granskningsmarkeringar i app-toolkit behandlades. Två partitionssträngar har tre alternativa former vardera. Se qa/app-toolkit-live-verified.tsv för de inskickade värdena.

### Enheter

46 tidigare saknade strängar har skickats till Babblebird. Se qa/settings-devices-live-verified.tsv. Äldre granskningsmarkeringar i området återstår att kontrollera.

### Systeminställningar

Alla 452 strängar rapporteras som översatta i Babblebird. De 109 tidigare saknade strängarna och en äldre fingeravtrycksbeskrivning har behandlats. Sex äldre enhetstexter har också granskats. Se qa/settings-system-live-verified.tsv och qa/devices-reviewed-live.tsv. Beskrivningsfält och pluralformer kontrollerades separat.

### Installation och förberedelser

Alla 342 strängar i install-luft-and-setup rapporteras som översatta. De 123 tidigare saknade strängarna kontrollerades mot källan. Fem behövde skickas in igen efter lagringskontrollen. Se qa/install-luft-live-verified.tsv. Separata detaljfält och paketpluraler granskades.

Barometer: 211 källsträngar jämfördes med svensk text och relevanta vyer i källkoden. Se qa/manual-review.tsv. Ändringarna är lokala.

Easel: 258 källsträngar jämfördes. Lagerlägen jämfördes med GIMPs svenska handbok. Se qa/manual-review.tsv. Ändringarna är lokala.

Mailman: svenska och engelska strängar jämfördes för mailman. Se qa/manual-review.tsv. Ändringarna är lokala.

Mailman: svenska och engelska strängar jämfördes för mailman-compose. Se qa/manual-review.tsv. Ändringarna är lokala.

Mailman: svenska och engelska strängar jämfördes för mailman-settings. Se qa/manual-review.tsv. Ändringarna är lokala.

Mailman: svenska och engelska strängar jämfördes för mailman-desktop. Se qa/manual-review.tsv. Ändringarna är lokala.

### Aktivitetsfält, utseende och fortsatt granskning

Babblebirds läsvy bekräftade 262 av 262 tidigare saknade strängar i taskbar-and-start och 161 av 161 i settings-look-and-feel. Se respektive *-live-verified.tsv. Några sparningar misslyckades under arbetet och skickades in igen efter kontroll. Fluent-strukturen jämfördes med källan. Två pluraluttryck för utskrift och filskickning lagras med likvärdig placering av texten i pluralgrenarna.

Barometer, Easel, Mailman och Disks har fått ytterligare lokala terminologiska och semantiska rättningar. De är lokala förslag tills Babblebird bekräftar dem. För Easels lagerlägen användes [GIMPs svenska handbok](https://docs.gimp.org/3.2/sv/gimp-concepts-layer-modes.html). De 18 äldre granskningsmarkeringarna jämfördes med aktuell engelska. Granskningen och rättningarna har skickats till Babblebird. Läsvyn rapporterar nu samtliga som översatta utan gamla granskningsmarkeringar. Se qa/stale-review-local.tsv för värden och status.

Återstående saknade översättningar finns i Schelf, Rover, Disks, Mailman, Easel och Barometer. Aktuellt antal måste hämtas från Babblebird före varje inskickning. Lokala utkast och automatiska kontroller bevisar inte att ändringarna är publicerade.

### Barometer, fortsatt inskickning

Läsvyn bekräftar 265 översättningar av Daniel Nylander i Barometer. Samtliga jämfördes med de lokala Fluent-värdena. Se qa/barometer-live-verified.tsv. Efter fortsatt inskickning saknas inga strängar i Barometer. Totalt återstår 3 033 saknade strängar i Luft. De lokala förslagen är inte alla publicerade.

### Easel, fortsatt inskickning

Läsvyn bekräftar 255 tidigare saknade översättningar av Daniel Nylander, jämförda med lokala Fluent-värden i qa/easel-live-verified.tsv. I Easel återstår 156 saknade strängar. Totalt återstår 2 931 i Luft enligt senaste läsningen. De återstående lokala förslagen är ännu inte verifierat publicerade.

Easel är nu komplett i Babblebirds läsvy. Alla 411 värden jämfördes med de lokala Fluent-värdena utan avvikelser. Se qa/easel-live-verified.tsv. Totalt återstår 2 775 strängar i Luft.

### Mailman, pågående inskickning

Vid senaste läsningen hade Mailman 144 av 410 värden som stämde med det lokala utkastet. 266 saknades. Se qa/mailman-live-verified.tsv. Totalt återstår 2 679 strängar i Luft. Formulären laddar ibland om med fördröjning, så källnyckel, engelsk text och sparat värde kontrolleras separat.

### Lokal kontroll av mappnamn

Schelf och Disks använder nu ”Hämtade filer” för mappen Downloads i de lokala förslagen. Statistik över hämtningar behåller ordet ”hämtningar”. Se qa/semantic-terminology-review.tsv. Ändringarna har ännu inte skickats till Babblebird.

Rover visar nu i det lokala förslaget att kommandot ändrar filägaren. Schelfs utgåvelista anger att en utgåva kommer från en annan kanal. Se samma granskningsfil.

### Webbplatsens leveranskontroll

Alla 195 webbplatssträngar i Babblebirds läsvy matchar den engelska källan och den svenska texten i [Lufts PR 22](https://github.com/Lantharos/Luft/pull/22) vid kontrollen. PR-huvudet var 2506edd3c28647b490888f6a1a11cdb3756582d7 och PR:n var öppen. 71 värden skiljer sig från huvudgrenen. Den publicerade sidan svarade med HTTP 200 och lang=sv, men visade fortfarande ”Start knows where everything is.” Den öppna PR:n innehåller ”Start vet var allt finns.” Full svensk driftsättning är därför inte verifierad. Se audit-website.py och qa/website-delivery.{json,tsv}. Textmatchning på startsidan omfattar endast enkla strängar utan uttryck eller HTML och kan missa andra sidors innehåll.

Mailman har efter ytterligare inskickning 192 av 410 värden som matchar lokala förslag. 218 saknas. Läsningen visar inga avvikande sparade värden. Totalt återstår 2 631 strängar i Luft.

Mailmans enkla textfält har skickats in. Läsvyn bekräftar 348 av 410 värden mot det lokala utkastet utan avvikelser. 62 strängar återstår, huvudsakligen med variabler eller pluralformer. Totalt återstår 2 475 i Luft. Se qa/mailman-live-verified.tsv.

Mailman är nu komplett i Babblebirds läsvy. Alla 410 värden matchar lokala förslag efter att nio likvärdiga extra one-grenar från redigeraren räknats som samma värde som den exakta 1-grenen. Se verify-live-area.py och qa/mailman-live-verified.tsv. Totalt återstår 2 413 strängar i Luft.

Disks: 164 av 532 värden matchar nu läsvyn. En rubrik rättades lokalt till plural efter jämförelse med källan och det sparade värdet. 368 saknas. Se qa/disks-live-verified.tsv och qa/semantic-terminology-review.tsv. Totalt återstår 2 317 strängar.

### Fortsatt granskning och leveranskontroll, 29 december

Vid senaste offentliga läsningen matchade 194 av 532 Disks-strängar det granskade utkastet. 338 saknades. Rover hade 24 av 723 och Schelf 20 av 1 270 matchande värden. Totalt saknades 2 287 strängar i Luft. Mailman, Easel och Barometer hade inga avvikelser vid jämförelsen. Se qa/*-live-verified.tsv.

De återstående utkasten för Disks, Rover och Schelf har gåtts igenom mot engelskan och relevanta kodställen. Ett urval av ändringar finns i qa/semantic-terminology-review.tsv. Bland annat förtydligades återkallad åtkomst vid borttagning av en AppImage, paketets signaturstatus, krypteringslägen och separata krypterade kopior. Granskningen är en språk- och källkodskontroll, utan körning av hela produkten.

Babblebirds inloggade redigerare returnerade serverfel vid laddning av stränglistan även efter ny GitHub-inloggning. De nya lokala rättningarna och de återstående utkasten har därför inte verifierats som inskickade. Fortsatt inskickning kräver att redigeraren fungerar igen. Den öppna webbplats-PR:n och driftsättningen redovisas ovan.

Kontrollerna kördes om för det lokala materialet med svlang, l10n-lint, hunspell-sv, svensk FOSS-terminologi, Fluent-syntax, variabel- och attributkontroller samt Lufts egna kontroller. Se qa/svlang-rules, qa/supplements och qa/native. l10n-lint rapporterar fortfarande varningar som kräver kontextbedömning. Stavningslistan omfattar även namn och teknisk syntax. Den automatiska kontrollen bevisar inte språklig kvalitet.

### Alternativ leverans via GitHub

När Babblebirds redigerare fortsatte returnera serverfel skapades [PR 23](https://github.com/Lantharos/Luft/pull/23) mot grenen `babblebird/translations` för integration i [PR 22](https://github.com/Lantharos/Luft/pull/22). PR 23 innehåller 3 244 saknade meddelanden i grenen och 108 granskade rättningar av befintliga värden. Av de 175 ursprungliga skillnaderna behölls 67. De 3 244 omfattar även översättningar som redan sparats i Babblebird men ännu saknades i PR-grenen vid jämförelsen.

PR-huvudet vid kontrollen var `90f123f0e703f6c0f14e5d93b88f97a50d8e650d`. Båda PR:erna var öppna. PR 23 är ännu inte sammanslagen och ändrar inte i sig Babblebirds redigerare eller den driftsatta webbplatsen.

Se qa/pr-23.patch, qa/pr-selected-corrections.txt, qa/pr-existing-differences.tsv och qa/pr-checks. Den kombinerade grenen hade svenska värden för samtliga 9 368 engelska meddelanden i 78 filer. Referens- och attributkontrollerna fann inga avvikelser. Lufts i18n-kontroll, 20 052 Fluent-renderingar, msgfmt och konsistenskontrollen passerade. l10n-lint rapporterade 0 fel och 1 072 varningar, främst ordlistejämförelser. svlang och hunspell markerade även tekniska namn och syntax. FOSS-terminologins kandidater finns i qa/pr-foss-terms och kräver kontextbedömning.

### Omgranskning efter att Babblebird-grenen ändrats

Babblebird uppdaterade målgrenen till `507b603cb67df48d25c8d6cab3cba3d84d3833df` medan PR 23 var öppen. PR:n fick då konflikter. Ändringarna stämdes av per Fluent-nyckel. 964 meddelanden fanns redan eller var likvärdiga, 2 287 lades till och 101 befintliga meddelanden rättades. De nio extra svenska pluralgrenarna med samma värde som den exakta ett-grenen behölls.

PR 23 uppdaterades med `205a305179c4292574f6c00742b1a7160a5049b3` och GitHub rapporterade den som sammanslagningsbar vid kontrollen. Den aktuella patchen i qa/pr-23.patch utgår från den nya målgrenen. Se qa/pr-reconcile.tsv och reconcile-pr-fallback.py. Kontrollerna kördes om på den sammanfogade arbetskopian. Alla 9 368 engelska meddelanden hade svenska motsvarigheter med matchande referenser och attribut efter normalisering av likvärdiga pluralgrenar. PR:n är fortfarande öppen och Babblebirds publicering samt webbplatsens driftsättning är ännu inte verifierade.

### Live editor and deployed routes, 29 December

The public Babblebird read view confirmed 233 of 532 Disks values against the reviewed catalog, leaving 299 missing. Rover matched 24 of 723 and Schelf 1,250 of 1,270. The public project snapshot reported 2,248 missing strings in total. See qa/disks-live-verified.tsv. These figures describe the editor snapshot and may change as submissions synchronize.

The deployed Swedish routes /sv, /sv/brand, /sv/download and /sv/privacy returned HTTP 200 with lang=sv. Literal comparison against the reviewed PR found 115 Swedish matches and 52 English matches across routes, including repeated shared strings. Another 37 matched neither, 32 were not comparable and 10 matched both. Dynamic expressions and markup limit this check. See audit-deployed-routes.py and qa/deployed-routes.{json,tsv}. The open PR remains necessary for the proposed catalog changes to reach the upstream branch.

### Rover, plural and updated PR checkpoint

Rovers tidsgräns för valvet fick en uttrycklig svensk singularform, ”Efter { $minutes } minut”. Den tidigare formen använde alltid ”minuter” utanför den exakta timmen. Ändringen finns i det lokala underlaget och i PR 23, commit `cd13d24c04295ee998cb9cb253d675b5449a6a4c`.

Den offentliga läsvyn bekräftade nu 242 av 532 Disks-värden, 27 av 723 Rover-värden och 23 av 1 270 Schelf-värden. Totalt återstod 2 233 strängar i Babblebird. Se respektive qa/*-live-verified.tsv. PR 23 var öppen och sammanslagningsbar vid kontrollen. Den kombinerade PR-katalogen klarade Lufts lint och 20 052 renderingar utan käll- eller svenska renderingsfel. De övriga kontrollernas begränsningar redovisas ovan.

### Live checkpoint after sequential editor review

Public Babblebird values now match the reviewed catalog for 269/532 Disks, 54/723 Rover and 50/1,270 Schelf strings. The project snapshot reports 2,152 missing strings in total. The per-area live verification TSV files were regenerated from the public read view. These counts do not establish deployment. PR 23 remains open and mergeable at cd13d24c04295ee998cb9cb253d675b5449a6a4c.

A targeted check of encryption and file-operation terminology compared the Swedish text with Rover's implementation. In particular, the restriction on hard links is supported by the file metadata check in apps/system/rover/desktop/src/encryption/files.rs.

### Residual English and upstream drift review

Upstream main at `11b79de5eb114bf0c88b08d31188a1811218a644` has no English Fluent catalog changes against the reviewed revision or the Babblebird base. Two English Markdown documentation pages changed. These pages use a separate documentation workflow and are outside the Fluent catalog coverage. See qa/source-drift.json.

A pattern comparison of all 9,368 messages found 379 identical English/Swedish patterns after the latest corrections. Most are names, keyboard labels, units, variables or cognates. A separate English-word scan flagged nine messages, including command names, markup and firmware menu labels. See qa/pr-identical-english.tsv and qa/pr-suspected-english.tsv. These scans are heuristic and do not establish semantic quality.

The policy link now has a Swedish label while retaining its official Google destination. Heft's blank paper template is “Tom”, and the WireGuard keepalive field explains the interval in Swedish. These changes are included in PR 23 at `fb25aca37d755526b1c93bb3ef3056b95118dfca`. The current public editor snapshot matched 271/532 Disks, 56/723 Rover and 52/1,270 Schelf strings. It reported 2,146 missing strings overall. The PR is open and mergeable. Live deployment remains unverified.

The PR description was updated to reflect editor recovery and the outstanding live strings. The patch in qa/pr-23.patch was replayed onto the Babblebird base in a clean worktree. Its resulting Git tree exactly matched PR 23 at fb25aca. See verify-pr-patch.sh and qa/pr-patch-replay.txt. The coverage checker validates the added Swedish singular's references against the plural branch before comparing it with English.

### Installation wording and PR checkpoint

PR 23 now includes the clarified Swedish wording for the migration partition GUID and the unsupported system partition layout, at `fcdccc8b2a5712cc03d650a31a5cc869079824c8`. Both changes were checked against the implementation. Luft's lint and 20,052 Fluent renders passed. The PR patch replay produced the identical Git tree.

The latest public Babblebird snapshot matched 8,200 of 10,383 reviewed values across Luft and its linked Roof catalog, with 52 differing and 2,131 missing. PR 23 was open and mergeable at the time of inspection. The public website still contains English text and deployment of the proposed translations has not been verified. See qa/live-pr-summary.json and qa/deployed-routes.json.

### Cancellation wording and live synchronization

PR 23 now also describes cancelled software operations explicitly and clarifies that removing a Flatpak app revokes access to its granted drives and folders. The changes were checked against Schelf's cancellation handling. The PR head is `0bf34a892362e332e00f7fd13ab8c76bfa7667b4`. Its patch replay matches the resulting tree, and the native lint and 20,052 render checks passed.

After saving the remaining reviewed differences and six encryption messages in Babblebird, the public snapshot matches 8,258 reviewed values with no differing saved values. 2,125 remain missing from the public editor and are included in the proposed catalogs. Both the Luft and Roof PRs were open and mergeable. The proposed changes still require upstream integration for deployment.

### Disk migration wording

PR 23 at `a784335` clarifies that a stopped computer resumes the move at the next start, and that a failed move removes the newly created data on the destination drive. The source UI and its error state were checked. Native lint, 20,052 Fluent renders, catalog coverage, and patch replay passed.

### Disks editor complete

The public Babblebird snapshot now contains all 532 Disks messages, with no differences from the revised catalog. The complete Luft/Roof comparison has 8,508 matches and 1,875 missing live entries, all in Rover and Schelf. The latter are included in the proposed catalogs.

PR 23 at `e6f1f7a` also clarifies the old-copy removal message and the description of app caches. The public editor confirms the former wording. Native lint, 20,052 Fluent renders, catalog coverage, and patch replay passed.

### Rover synchronization checkpoint

The public editor now matches 181 of 723 Rover messages. Across Luft and Roof, 8,628 values match and 1,755 are missing, with no differing saved values. Disks remains complete. The open PRs contain the remaining proposals.

### Public catalog checkpoint

The public snapshot matches 8,760 reviewed values with no differing saved values. Rover matches 313/723, Disks 532/532 and Schelf 57/1,270. The remaining 1,623 values are in the proposed catalogs. This verifies editor content, not deployment.

### Official delivery correction

The duplicate proposal PR #23 was closed. Luft #22 and Roof #1 are both opened by the Babblebird app and remain the official delivery PRs. The local proposal is retained as review material. The public editor now matches 8,791 values with no differing saved values, including 344/723 Rover, 532/532 Disks and 57/1,270 Schelf. 1,592 remain missing from the public editor. No deployment is implied.

### Further Rover language review

The rename options now describe title case and case-sensitive matching in Swedish, checked against the rename implementation. The Google sign-in message names Google Drive explicitly. These three corrections are local proposals pending Babblebird saves. The editor returned a save error and the project page returned HTTP 500. The latest independently verified public snapshot matches 8,797 values, with 1,586 missing.

### Schelf contextual review

Checked the CLI permission list against store.rs and the developer token list against People.svelte. Changed the connection permission to an infinitive, clarified read-only access, and clarified that a token has not been used yet. These edits remain local pending successful Babblebird saves.

### Additional Schelf source review

Reviewed CLI permission and trust messages against their usage, clarified when permission changes take effect, and corrected the release promotion label after checking release.promoted_from in Releases.svelte. Additional corrections are local pending successful official saves. Babblebird status reports operational, but the signed-in Luft project page returned 500.

### Schelf permission and interface review

Reviewed the remaining Schelf labels against their English patterns and selected implementation contexts. Corrected permission timing, release promotion, replacement prompts and technical instructions. qa/local-review-deltas.tsv compares the local catalog with the closed proposal, including earlier changes. These corrections await Babblebird submission.

### Local review against the public editor

The latest comparison uses the archived local catalog, including the recent Schelf edits. It found 8,736 matches, 61 differing saved values and 1,586 missing values across Luft and Roof. See qa/live-local-summary.json and qa/live-local-differences.tsv. The existing wording for metered connections and WireGuard public keys was retained after checking its meaning and consistency. The local-review-deltas file escapes embedded newlines and tabs.
