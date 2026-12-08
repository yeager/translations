# MuseScore Studio: granskning av svensk l10n

Katalogerna gäller MuseScore Studio 4.7.8 (källsnapshot 2026-12-03). Granskningen gäller endast `sv`; `sv_SE` har inte ändrats. Svenska måltexter granskades mot engelska källsträngar, Qt-kontexter och instrumentkommentarer. Tidigare svenska översättningar användes inte som facit.

## Terminologi och fel som rättats

`musescore-terminology.csv` dokumenterar termer och kontext. Exempel:

- `score`: **partitur** för dokumentet i redigeraren och filåtgärder; **noter** för offentliga verk på MuseScore.com.
- `staff` / `staves`: **notrad** / **notrader**; `voice` i notskrift: **stämma**.
- `measure repeat`: **taktrepris**; `tie`: **bindebåge**; `slur`: **legatobåge**.
- `hammered dulcimer`: **hackbräde**; mountain/Appalachian dulcimer: **appalachisk dulcimer**. Svensk specialisttext belägger den lokaliserade formen. *Dulcimer* behålls för att skilja den knäppta, bandförsedda cittran från det hamrade instrumentet.
- steel pan: **stålpanna**, plural **stålpannor**; instrumentnamn och varianter har granskats i sammanhang.

Granskningen rättade bland annat felöversatta stålpannor, engelska eller felaktiga instrumentnamn, tuplettexter, stavfel, citattecken och kortkommandon. Den korrigerade också panflöjtsbeskrivningen, instrumentbeskrivningar, en importinstruktion, en ljudav/på-inställning och Unicode-områdesnamn. Engelska etiketter för Braille ersattes med punktskrift och stavningen av gagaku rättades. Flera grammatikfel rättades, och terminologin skiljer nu mellan sidbrytningar och systembrytningar. Den generiska palettetiketten översattes också.

Kontextgranskningen rättade också falsk-vän-översättningen av *engraving* som ”tryck” och flera fel där *score* hade blivit ”stycke” eller ”notblad”; termerna rättades till **notbild**, **partitur** eller **noter** efter sammanhang. En felaktig justeringsöversättning samt palett-, klammer-, systemtext- och notnamnstermer rättades också. Layoutinställningarna skiljer nu korrekt mellan notsystem och notrader. Bindebåge och legatobåge används konsekvent för tie och slur, även i partiella bågar och åtgärdsnamn. Ett notskaftsstreck hade felaktigt blivit en tvärbalk och rättades till snedstreck på notskaft. Tonartsförtecken, systemhuvud, avstånd mellan notrader och minsta avstånd mellan sångtextens stavelser har också korrigerats i stilinställningarna. Stavfel i högkontrast- och tenutoetiketter samt MIDI- och säkerhetskopieringstexter har rättats. Export- och inställningsgenomgången rättade även statusen för ljudbearbetning, molnsynkronisering, ljudbitdjup och notposition vid MNX-export. MIDI-velocity heter nu anslagsstyrka även i note properties och inspektorn. Filflödet skiljer tydligare mellan lokal sparning, molnsynkronisering och återställning till senast sparade version. Notinmatning och redigering använder nu konsekventa etiketter för notvärden och transponerad tonhöjd. Repetitionsbokstäver benämns enligt den svenska handboken, och layout-/tillgänglighetsetiketter har språkgranskats. Dragspelssymbolernas etiketter har också fått svensk terminologi. Gitarrens tremolo bar-notationsobjekt benämns enligt handboken som tremolo-linje, och ytterligare egenskaps- och balketiketter har förtydligats. Gitarrglidningar benämns enligt handbokens Glid in/Glid ut, och egenskapsnamn för ornament och gitarrdykningar har korrigerats. Stavfel och en kvarlämnad engelsk menyrad har också rättats. Tydliga interpunktionsfel i etiketter och beskrivningar har också rättats. Notinmatningens snabbkommandon har språkgranskats för tydligare riktning och markering. Bracket-objekt kallas klamrar, brace skiljs ut som svängd klammer när formen är relevant, medan balk används för beam; även den versala etiketten för skaftstreck har rättats. Tonart och tonartsförtecken skiljs åt i objektetiketter och felmeddelanden. Klingande tonhöjd används enligt handbokens term och transponeringsdialogens val har förtydligats. Avståndsinställningar skiljer klav från tonartsförtecken. Septim och intervallriktningarna ovanför/nedanför är nu konsekventa mellan menyer och egenskaper. Punkterade notvärden och nothuvudets notvärde anges tydligare. Intervallnamnet unison har ersatts med den svenska termen prim; intervallriktningar skrivs konsekvent som ovanför/nedanför. Ackordsymbolernas basnotskala och tilläggsinställningar har förtydligats. MIDI-importfraser, bildformatet Bitmapp, notpunktens position, synlighet för tillfälliga förtecken och klammeretiketter, radavstånd och noternas sidmarginaler och importfelmeddelanden, diagnostikkommandot för tillgänglighetsträdet, kortkommandobekräftelser, konsekventa positionsval och felaktiga pronomen i partiturfelmeddelanden, integritetspolicy, notpunkter och korta svenska åtgärdsnamn har språkgranskats. Korrigerade även en felöversatt gitarrdykningsposition i tabulatur, pluralhanteringen för valda system, avståndet mellan notrader i ackolad och svensk hjälptext för tabulatur och typsnitt; MNX-felmeddelandets skiljetecken och formulering förbättrades.

Den fortsatta genomgången har bland annat rättat ytterligare 37 meddelandemål i huvudkatalogen. Den hittade bland annat en felaktig pluralform för ambitus, en missvisande plural för dynamikmarkeringar, engelska gitarrdykningsetiketter och den onaturliga formen ”autoplacera”. Snapshotdiffen har uppdaterats från käll-/kontextnycklar och Qt-pluralformer, utan XML-indrag. En omräkning direkt mot snapshotfilerna visar nu 1416 ändrade meddelandemål i huvudkatalogen och 548 i instrumentkatalogen (1964 tillsammans), motsvarande 2030 ändrade målformer.

Se `*-transifex-diff-latest.json` för ändringslistan och `review-report.json` för kontrollresultaten.

En oberoende kontroll av engelska-identiska metadataetiketter hittade **Revision:** i panelen Projektinformation. Källan visar MuseScores revisionsidentifierare för programversionen som senast sparade partituret; den heter nu **Källkodsrevision:** i linje med Om-dialogen. Termen är tillagd i ordlistan, och granskningskön med exakta engelska/svenska träffar har räknats ned till 1372. Se `project-properties-revision-label-review-20261208.json`.

En separat terminologikontroll granskade det engelska-identiska instrumentnamnet *Pardessus de viole* och kortnamnet *Pds. v.*. Den svenska instrumenttesaurusen och NE använder det franska namnet; ingen separat svensk motsvarighet hittades. Namnet behålls därför i spårnamn, fullständigt namn och kortnamn. De tre kandidaterna är borttagna ur granskningskön. Se `pardessus-de-viole-terminology-review-20261208.json`.

En samma kontroll granskades sex poster för *Oboe d’amore* och *Oboe da caccia*. MIMO anger båda som svenska föredragna instrumentnamn; *Jagdoboe* är den tyska termen, inte den svenska. Namnen och deras kortformer behålls, dokumenteras i ordlistan och tas bort ur granskningskön. Se `oboe-family-canonical-names-review-20261208.json`.

Ordlistans struktur kontrollerades också: dubblettposterna för *key signature* och *harmonics* slogs ihop utan att tappa kontextreglerna. Den innehåller nu 341 unika termer, utan dubblettnycklar; kontrollen finns i `terminology-glossary-dedup-review-20261208.json`.

## Validering

- `musescore_sv.ts`: 7,425 meddelanden, 0 tomma/unfinished; l10n-lint: 0 fel, 32 varningar. svlang: 0 anglicismträffar; dess 10 skrivregelträffar gäller avsiktliga dynamiksymboler som `ppp` och `fff`. Qt `lrelease` kompilerades om i den senaste uppföljningen: 7 425 färdiga översättningar.
- `instruments_sv.ts`: 3,171 meddelanden, 0 tomma/unfinished; l10n-lint: 0 fel, 241 varningar. svlang: 0 anglicismträffar och 0 skrivregelfel. Qt `lrelease` kompilerades om i den senaste uppföljningen: 3 171 färdiga översättningar.
- Sedan de sparade Transifex-snapshotsen har 1964 meddelanden ändrats (1416 i huvudkatalogen och 548 i instrumentkatalogen), motsvarande 2030 ändrade målformer (1482 respektive 548). XML-indrag i pluralformer normaliseras före jämförelsen. Källfälten matchar originalen i båda katalogerna. De 273 l10n-lint-varningarna är åtskilda från felräkningen och granskas i JSON-rapporterna.

Se `review-report.json`, `musescore-terminology-audit.json`, `*-lint-latest*.json` och `*-svlang-latest.json` för resultat.

## Kvarvarande granskningsarbete

`english-identical-current-review.json` listar strängar där måltexten fortfarande är identisk med engelska. Listan innehåller 1372 kandidater och har räknats om från de aktuella katalogerna genom exakt jämförelse mellan källa och minst en färdig svensk målform. Många är musiktermer, egennamn eller tonbeteckningar; listan är en granskningskö och inte en felräkning.

En semantisk genomgång av instrumentbeskrivningarna rättade *simple-system* för den irländska flöjten till **enkelt klaffsystem**, så texten beskriver instrumentets mekanik i stället för att kalla flöjten enkel. De fem dizi-varianterna med **traversflöjt** har samordnats med den sjätte till **tvärflöjt**. G-dizi-texten anger redan den vanligaste varianten. Begreppet *simple system* avser flöjtsystemets hål och klaffar, enligt [Dayton C. Miller Flute Collection vid Library of Congress](https://findingaids.loc.gov/exist_collections/ead3pdf/music/2004/mu004001.pdf#page=14) och svensk benämning av dizi som tvärflöjt finns hos [FokusKina](https://fokuskina.se/artiklar-i-urval-traditioner-scenkonst-litteratur-konst/traditionella-kinesiska-musikinstrument). Instrumentkatalogen kompilerades med Qt: 3171 färdiga översättningar, 0 unfinished. l10n-lint gav 0 fel och 236 varningar; svlang gav 0 anglicismer och 0 skrivregelfel. Se `instrument-description-semantics-pass-3-qa.json`.

En ytterligare precisionsgranskning av instrumentbeskrivningarna återställde **resonatorrör** i två marimbabeskrivningar, samordnade formuleringen om Shonafolkets mbira, tog bort en onödig engelsk språkmarkör vid cornettino och gjorde parentesen för orkestertrombon idiomatisk. Katalogen kompilerades med 3171 färdiga översättningar. l10n-lint gav 0 fel och 236 varningar; svlang gav 0 anglicismer och 0 skrivregelfel. Hunspell markerade några specialistord och sammansättningar, som granskades manuellt. Se `instrument-description-semantics-pass-4-qa.json`.

En faktakontroll rättade också klavikordets beskrivning så att det framgår att tangenterna anslår metallsträngarna och bestämmer deras klingande längd. Cimbassotexten anger nu korrekt att instrumentet främst förekommer i partitur till italienska operor från 1800-talet. l10n-lint gav 0 fel och 236 varningar, svlang 0 anglicismer och 0 skrivregelfel; Qt kompilerade 3171 färdiga översättningar. Hunspell markerade *cimbasson*, som kontrollerades som instrumentnamn. Se `instrument-description-semantics-pass-5-qa.json`.

En kontroll av korta instrumentbeskrivningar tog bort en kvarlämnad engelsk synonym: Ratchet beskrivs nu som ”Harskramla, även kallad kuggskramla”, med stöd i NE. Granskningen bekräftade också ackolad som term i de aktuella grand staff-beskrivningarna. Se `instrument-description-short-terms-review-qa.json`.

En terminologigenomgång rättade nio instrumentbeskrivningar från ”Orff-skolan” till **Orff Schulwerk**, som är namnet på en musikpedagogisk inriktning och dess instrumentarium. Se `orff-schulwerk-description-terminology-qa.json`.

Kortnamnet **Slt. Dr.** för Slit Drum var kvar på engelska trots att instrumentnamnet heter **slitstrumma** på svenska. Det är nu **Slitstr.** enligt MIMO:s svenska term. Se `instrument-shortname-slit-drum-review-qa.json`.

Spårnamnet och det fullständiga namnet för Cimbasso är nu **Cimbasson**, samma svenska form som i den redan granskade beskrivningen. Svenska musiker och orkesterkällor använder formen *cimbasson* vid sidan av det internationella *cimbasso*. Se `instrument-cimbasso-label-terminology-review-qa.json`.

En terminologikontroll av notationsförhållandet rättade tre gitarrbeskrivningar: de anger nu att gitarren noteras i G-klav en oktav över klingande tonhöjd. Den tidigare formuleringen kunde läsas som att klaven klingade lägre. Katalogen validerades på nytt: 0 l10n-lint-fel, 236 varningar, 0 svlang-anglicismer, 0 skrivregelfel och 3171 Qt-översättningar kompilerade. Se `instrument-description-guitar-notation-pass-qa.json`.

En terminologikontroll samordnade de två integritetstexterna: *personal information* heter nu **personuppgifter** i båda. Jag kontrollerade också katalogerna mot tidigare språkönskemål: inga förekomster av **editera** eller **vänligen** hittades. Huvudkatalogen kompilerades med 7425 färdiga översättningar; l10n-lint gav 0 fel och svlang hittade inga anglicismer. Se `privacy-data-protection-terminology-review-qa.json`.

En terminologigenomgång av fem kelhornsbeskrivningar ersatte det kompakta **1900-talsinstrument** med **instrument från 1900-talet**. Samma genomgång verifierade **cornamuse** mot svensk renässansmusik och akademisk instrumentforskning: den tidigare formen *kornamus* saknade belägg. Instrumentnamnen följer nu källformen, och spårnamnet är singular **Cornamuse** medan pluralen **Cornamuser** bara används där källan har plural. Katalogen har 3171 färdiga översättningar, 0 l10n-lint-fel, 236 varningar och 0 svlang-anglicismer. Ordlistan har uppdaterats och Hunspell-träffarna för facktermerna granskats. Se `instrument-cornamuse-terminology-review-qa.json`.

En radgranskning av kortnamn i bleckblås- och gemshornsfamiljerna tog bort felstavade former som **sighn**, **sihn** och **sigh**. De svenska kortnamnen skriver nu ut **signalhorn** med kortare familjeprefix; gemshornens kryptiska Ghn-former har ersatts med läsbara namn. Fiscorns kortnamn är **Basflygelhorn**, den svenska MIMO-termen för bass flugelhorn. **Tuned Klaxon Horns** heter nu **Stämda signalhorn** i plural. l10n-lint gav 0 fel, svlang 0 anglicismer, katalogerna hade 0 konsekvensproblem och Qt kompilerade 3171 färdiga översättningar. Se `instrument-score-shortnames-review-qa.json`.

En termkontroll rättade fife-spårnamnet från det generiska **Pipa** till **Fältpipa**, i linje med det fullständiga instrumentnamnet och dess beskrivning. Kortnamnet för C-dizi är nu **C-di.** så tonartsbeteckningen inte tappas. Instrumentkatalogen validerades med 3171 färdiga översättningar, 0 l10n-lint-fel, 0 svlang-anglicismer och 0 konsekvensavvikelser mellan katalogerna. Se `instrument-fife-dizi-name-review-qa.json`.

## Inskickning

Inte uppladdat till MuseScore/Transifex. Denna katalog är en lokal granskningskopia. Granskningen fortsätter; filerna har inte laddats upp till MuseScore/Transifex.

Den senaste föregående granskningen rättade nio GM-trumljudsetiketter: golvtom skrevs som sammansättning, Low-Mid/Hi-Mid Tom blev låg-/hög-mellantom, Short/Long Whistle översattes med substantivet vissling, Ride Bell blev Klocka på ridecymbal och Cowbell Low/High fick naturlig svensk ordföljd. ”Briljans” används för synthklangens brightness; ”atmosfär”, ”distorsion”, ”överstyrd” och ”science fiction” ersätter engelska kanalnamn. De uppdaterade måltexterna kontrollerades på nytt med l10n-lint, svlang och Hunspell svenska.


I den fortsatta UI-granskningen blev Om-dialogens *Revision* **Källkodsrevision** och stilrubriken *Bends* **Tonböjningar**. *Voltas* behölls som **Voltas** enligt ordlistan och den angränsande stilkategorin; *Position*, *Version* och *Text* är redan naturliga svenska ord. Den fullständiga listan över exakt engelsk-svenska matchningar har räknats om direkt från båda katalogerna och innehåller nu 1372 poster. Den är en granskningskö, inte en felräkning.

En korsjämförelse mellan huvud- och instrumentkatalogen hittade den falska vännen *harmonics* → ”harmonik” i gitarrens uppspelningskanal och två speltekniksetiketter. Svensk gitarrterminologi använder **flageolett** för den här tekniken; alla tre förekomster har nu rättats till **flageolett/flageoletter**, och termen är tillagd i ordlistan. Båda katalogerna gav 0 l10n-lint-fel och 0 svlang-anglicismer; Hunspell svenska gav inga okända ord för de ändrade formerna.

En kontroll av dynamikinställningarna hittade två rubriker där crescendo-/diminuendopilar hade utelämnats och en inställning där *dynamics* felaktigt blivit **dynamiker**. Rubrikerna nämner nu både dynamikbeteckningar och crescendo-/diminuendopilar, och inställningstexten säger ”När de infogas ska dynamikbeteckningar och crescendo-/diminuendopilar påverka”. Huvudkatalogen är fortfarande XML-giltig, med 0 l10n-lint-fel och 0 svlang-anglicismer. Hunspell markerar de sammansatta facktermerna, som har kontrollerats mot ordlistan och befintligt språkbruk i katalogen.

En kontroll av notrads- och stämval rättade fem UI-mål: ”Alla stämmor i instrument” blev ”Alla stämmor i instrumentet” på två ställen, ”På notrad” blev ”På notraden” i två kontroller, och alternativet för alla stämmor på just en notrad fick en tydligare ordföljd.


Gitarrterminologin granskades på nytt över åtgärder, inspektorn, paletten och stilinställningarna. Bend, hammer-on/pull-off och tapping används som etablerade svenska gitarrtermer, men blandade former som ”gitarr-bends” rättades till ”gitarr-bends” endast där sammansättningen fungerar, och handangivelserna ändrades till ”tapping med vänster/höger hand”. Böjnings- och bendbenämningar samordnades efter respektive funktion; källkommentarerna användes för Dip och Scoop. Ändringarna kontrollerades med l10n-lint (0 fel, 57 varningar), svlang (0 anglicismträffar) och XML-parser. Hunspell svenska markerar de etablerade engelska gitarrtermerna bend, tapping, hammer-on och pull-off som okända; de är dokumenterade i termlistan.


Granskningen av engelsk-identiska strängar hittade kvarlämnade vanliga GM-kanalnamn i instrumentkatalogen. Effekt-/synthkanalerna *soundtrack*, *goblins* och *halo* heter nu **filmmusik**, **troll** och **gloria**. Kanalnamnen *slap* och *pop* behölls eftersom de är etablerade namn på elbastekniker; *new age* behölls som genre. Instrumentnamn, notnamn och italienska notations-/speltekniktermer räknas inte som oöversatta UI-strängar.


En kontroll av instrumentfamiljernas kvarvarande engelska matchningar fann åtta etiketter med engelska pluraländelser: *Rauschpfeifes*, *Shenais*, *Chalumeaus*, *Xaphoons*, *Tarogatos*, *Shengs*, *Rag Dungs* och *Erhus*. De har ersatts med korta etiketter som följer de singulara instrumentnamnen i samma katalog: **Rauschpfeife**, **Shehnai**, **Chalumeau**, **Xaphoon**, **Tarogato**, **Sheng**, **Rag dung** och **Erhu**.


Två återstående etiketter i huvudkatalogen hade en faktisk översättningsmöjlighet: speltekniken *Ring* heter nu **Låt klinga**, och säckpipeornamentet *Bubbly* heter **Darodo**. Den senare är den etablerade fackbenämningen på ornamenttypen, även kallad ”bubbly note”.


En terminologikontroll mellan huvud- och instrumentkatalogen hittade *Distortion* som kvarlämnad engelsk etikett i gitarrens spelteknik, trots att motsvarande svenska kanalterm och ordlistan använder **Distorsion**. Huvudkatalogens etikett har nu samma svenska form.


Instrumentbeskrivningarna språkgranskades med särskilt fokus på teknisk precision. En barytonhornsbeskrivning säger nu uttryckligen att noteringen är i klingande tonhöjd, och oud-beskrivningen har skrivits om från det onaturliga ”kortlutat” till en begriplig beskrivning av ett bandlöst stränginstrument med kort hals av samma typ som en luta. Ändrade ord kontrollerades med Hunspell; l10n-lint gav 0 fel och svlang 0 anglicismer.


En större terminologigenomgång av General MIDI-syntarna rättade 54 måltexter i instrumentkatalogen. Engelska namn som *Atmosphere-synt*, *Brightness-synt*, *Goblins-synt*, *Sci-fi-synt* och *Soundtrack-synt* ersattes med svenska namn. Beskrivningarna använder nu **syntmatta** för *synth pad*, **bleckblåssynt** för *brass synthesizer* och svenska former av ljudprogrammen. Även MIDI-kanalnamn och beskrivningen av bleckblåssektionens notering justerades. En tidigare ändring från *halo* till *gloria* korrigerades: **halo** är redan ett svenskt ord och passar kanalnamnet bättre.


Granskningen av instrumentkatalogens lintvarningar hittade tre trackName-etiketter för tabulatur med en ogrundad slutpunkt. Punkterna togs bort. De återstående 230 varningarna klassificerades: 227 gäller förkortade instrumentnamn (shortName) och tre gäller tonartsvarianter (traitName), där liten begynnelsebokstav är korrekt på svenska. Inga beskrivningar eller fullständiga instrumentnamn berörs av varningarna.


Granskningen av instrumentkatalogens lintvarningar hittade tre trackName-etiketter för tabulatur med en ogrundad slutpunkt. Punkterna togs bort. De återstående varningarna klassificerades: 227 gäller förkortade instrumentnamn (shortName) och tre gäller tonartsvarianter (traitName), där liten begynnelsebokstav är korrekt på svenska. Inga beskrivningar eller fullständiga instrumentnamn berörs av varningarna.


En separat namnkontroll rättade två saxofonförkortningar som hade brutits av kolon mitt i ord: **Sopiss.sax.** för sopranissimosaxofon och **Sopino.sax.** för sopraninosaxofon.


En kontroll av besläktade instrumentnamn hittade ett sakfel: Rotary Organ hade översatts till **vevpositiv**, ett annat slags instrument. Namnet anger nu en Hammondorgel med Lesliehögtalare. **Grand Piano** heter nu **Flygel**, stämda gongar står i plural, och *cello steel pans* benämns cellostålpannor i både beskrivning och namn. Den senaste instrumentdiffen omfattar totalt 434 ändrade meddelandemål. XML är giltig; l10n-lint gav 0 fel och 236 varningar, svlang 0 anglicismer. Hunspell markerar *cellostålpannor* och *gongar*, som är kontrollerade som fackord och böjningsform.

En terminologikontroll av Orff-instrumenten ersatte kvarlämnat *glockenspiel* och de onaturliga formerna *Sopran-Orffklockspel/Alt-Orffklockspel*. Beskrivningarna använder nu **sopranklockspel** och **altklockspel**, och instrumentnamnen **Orff-sopranklockspel** respektive **Orff-altklockspel**. Svenska produktkataloger använder benämningen klockspel för dessa instrument. Kontrollen gav 0 l10n-lint-fel och 0 svlang-anglicismer.

En fortsatt kontroll rättade säckpipeornamentet *Double strike on B* till **Dubbelt slag på B**, förbättrade den felbildade Unicode-etiketten *CJK Compatibility Ideographs Supplement* och språkgranskade avståndstexten för femlinjig notrad. Snapshotdiffarna har nu räknats om med normalisering av blanksteg i Qt-pluralformer: 1008 ändrade meddelandemål i huvudkatalogen och 386 i instrumentkatalogen.

En språkkontroll av den längre välkomsttexten till Mastering MuseScore rättade onaturlig kommatering och styltiga formuleringar utan att ändra innehållet. Inställningen för automatisk centrering talar nu om instrument med ackolad i stället för det kompakta och svårlästa ”ackoladinstrument”. Huvudkatalogen har 0 l10n-lint-fel och 0 svlang-anglicismer.

En termgenomgång rättade *gap rests* till **utfyllnadspauser** i stället för tomma notpositioner. Texten för reprisernas antal uppspelningar har gjorts begripligare, och bend på en grace note använder termlistans **prydnadsnot**. Upprall-, downprall- och prallprallinjerna har fått konsekventa svenska sammansättningar. Kontrollerna gav 0 l10n-lint-fel och 0 svlang-anglicismer.


En terminologipass rättade riktningen i **Mordent nedåt**, förtydligade att hårnålslinjer fäster mot och justeras mot **dynamikbeteckningar**, samt bytte *Litet bend* till det böjningsneutrala **Lätt bend**. Huvudkatalogen validerades som XML, l10n-lint gav 0 fel och 57 varningar, och svlang hittade inga anglicismer. Hunspell markerade specialistord och etablerade gitarrtermer, som kontrollerades mot termlistan.


En kontroll av engelska instrumentnamn hittade en falsk vän: **Slap** var översatt till ”Handslag”, som betyder greeting på svenska. Källkommentaren anger ”Hand slap”, och katalogen har separat instrumentet Hand Clap. Namnet är nu **Handsmäll**, Hand Clap förblir **Handklapp**, och kortformen ändrades till **Hsm.** Instrumentkatalogen är giltig XML; l10n-lint gav 0 fel och svlang hittade inga anglicismer. Hunspell godkände *Handsmäll*.


I samma slagverksfamilj togs onödiga bindestreck bort i **Marschvirveltrumma**, **Marschtenortrummor** och **Marschbastrummor**. Sammansättningarna kontrollerades med svlang; Hunspell godkände två och det tredje verifierades som marsch + tenor + trumma. XML är giltig, l10n-lint gav 0 fel och svlang hittade inga anglicismer.


En kontroll av verktygsfönstrets titelrad hittade två onaturliga auto-hide-kalkeringar. De heter nu **Dölj automatiskt** och **Inaktivera automatisk döljning**. Huvudkatalogen är giltig XML; l10n-lint gav 0 fel och svlang hittade inga anglicismer.


En kontroll av tekniska felmeddelanden och skärmläsaråtgärder rättade den kvarlämnade termen *byte offset* till katalogens etablerade **byteförskjutning**. ”Nästa/föregående del-element” blev **Nästa/föregående element i segmentet**. Huvudkatalogen är giltig XML; l10n-lint gav 0 fel och svlang hittade inga anglicismer.


En terminologikontroll jämförde *Nashville number(s)* med MuseScores svenska handbok. De fyra förekomsterna använder nu konsekvent **Nashville-notation** i stället för ”Nashville-siffra” eller ”Nashville-analys”. XML är giltig; l10n-lint gav 0 fel, svlang hittade inga anglicismer och Hunspell godkände termen.


En kontroll av kvarlämnade gitarrtermer verifierade att **Pre-bend** saknar etablerad svensk motsvarighet enligt svensk gitarrvägledning. Termlistan skiljer nu också bassgitarrteknikerna **Slap** och **Pop** från GM-slagverksljudet *Smäll* och instrumentnamnet **Handsmäll**.


En kontroll av solmisationsnamnen i nothuvudgruppen bytte **Ti** till svenskans **Si** i standard-, Walker-, Funk- och Name-etiketterna. SAOB anger si som stavelsen och ti som variant. Hunspell godkände Si; l10n-lint gav 0 fel och svlang inga anglicismer.


En kontroll av inställningarna för flertaktspauser rättade **H-balk** till **H-streck**. MuseScore beskriver H-bar som ett tjockt horisontellt streck; ”balk” syftar på notbalken och kunde därför vilseleda. Alla fyra relaterade etiketter är uppdaterade. XML är giltig, l10n-lint gav 0 fel, svlang inga anglicismer och Hunspell godkände termen.


En kontroll av Arkiv-menyn visade att **Spara andra** är ett grammatikfel i undermenyn för att spara kopia eller markering. Rubriken heter nu **Fler sparalternativ**. l10n-lint gav 0 fel, svlang inga anglicismer, Hunspell godkände texten och XML är giltig.


En kontroll av exportdialogen visade att knappen **Töm val** kör `setAllSelected(false)`. Den heter nu **Avmarkera alla**, i par med **Markera alla**. XML är giltig; l10n-lint gav 0 fel, svlang inga anglicismer och Hunspell godkände texten.


Granskningen samordnade också **Spara utdrag** med resultatet av kommandot *Save selection*. Filnamnsförslaget använder redan ”utdrag”; ”markering” reserveras för det valda området i notbilden.


Skärmläsarens etikett **Listval** är nu **Listmarkering**, i linje med felmeddelandets benämning på samma typ av noturval.


På MuseScores startsida öppnar knappen **Öppna ett annat partitur…** nu uttryckligen ett partitur; den tidigare etiketten ”Öppna annat…” var otydlig och grammatiskt ofullständig.


Tre kontextberoende **Other**-etiketter fick grammatiskt rätt form: **Övrigt** som avsnittsrubrik, **Annat:** som alternativ för egen tidsartsvisning och **Övriga** för instrumentgruppen.


Kommandon som stänger av funktioner använder nu konsekvent **inaktivera**, i linje med statusetiketterna **Inaktiverad/Inaktiverade**.


Felmeddelandet vid uppdateringsproblem använder nu **Tyvärr, försök igen senare** i stället för den onaturliga direktöversättningen ”Ledsen – prova igen senare”.


Granskning av engelska gränssnittsetiketter hittade att mixerns huvudkanal fortfarande hette **Master**. Den heter nu **Huvudutgång**, i kontrast till Aux-sändningar. Granskningen av enheten *Millimeter (mm)* bekräftade att den befintliga svenska stavningen är korrekt. `lrelease` avslöjade även en felaktigt formaterad pluralpost för *Stem slash(es)*; måltexterna behölls men Qt-markupen reparerades.


En kontroll av engelska speltekniksetiketter rättade **Overdrive** till **Överstyrning** i både tekniklistan och paletten. Termen är dokumenterad och samordnad med kanalbeskrivningens **överstyrd**.


En språkgranskning av välkomstflödet rättade den grammatiskt felaktiga formuleringen ”Bakom den här dialogen är …” och bytte navigeringsetiketten **Lärande** till **Lär dig**. Beskrivningen av handledningsspellistan använder nu det idiomatiska **sammanställt en spellista**. Ändringarna klarade l10n-lint, svlang, Hunspell svenska och Qt-kompilering.


En terminologigenomgång rättade **utökning** till **tillägg** för installerbara tillägg och Unicode-block, och samordnade 11 Unicode-namn med vedertagen svensk användning. Musikaliska förlängningslinjer behåller termen **förlängningslinje**.


Unicode-granskningen rättade också felöversättningen **Tilläggspunktering** för *Supplemental Punctuation* och grammatikfel i flera Extended-block, bland annat Devanagari och Etiopiska. Piltillägg, matematiska operatortillägg, CJK-ordstammar och variationsväljare följer nu samma svenska mönster som i teckentabellen.


En sista kontextkontroll rättade tillgänglighetsetiketten **Learn tab bar** till **Flikraden på sidan Lär dig**, i linje med sidnamnet och den befintliga termen *Flikrad*. Unicode-rubriken *Phonetic Extensions Supplement* heter nu **Kompletterande fonetiska tillägg**.


En kontroll av taktarts- och förteckenetiketter rättade **numreringssträng** till **täljarsträng**, preciserade **korsförtecken** i valet mellan kors och b-förtecken och ändrade den missvisande imperativformen **Korsa notrader** till **Över flera notrader**. Den sista etiketten beskriver placeringen av stora taktarter över flera notrader enligt MuseScores handbok. XML, Qt-kompilering, svlang och termkonsekvens kontrollerades. l10n-lint kunde inte köras i denna miljö.


Tre instrumentbeskrivningar för tin whistle kallade tidigare instrumentet generiskt **Pipa**. De anger nu **Tin whistle stämd i D/C/B♭**, så beskrivningarna matchar instrumentnamnen. Termen dokumenterades i ordlistan efter kontroll mot svensk instrumentterminologi.


Blockflöjten **Garklein Recorder** hade namnet ”Garklein” även i instrumentets långa namn. Det fullständiga instrumentnamnet är nu **Garkleinblockflöjt**; den korta partiturformen är **Garklein**. Beskrivningen och svenska blockflöjtskällor stöder att Garklein är en storlek inom blockflöjtsfamiljen.


En kontroll av två munstycksbeskrivningar rättade den bokstavliga formuleringen **djup gryta** till bleckblåstermen **djup kupa**. Beskrivningen av alphoorn använder nu **koniskt tonrör** och **skålformat munstycke**. Termerna har lagts till i ordlistan där det är relevant.


En jämförelse mellan varianter rättade en liten skillnad i de två likadana sarrusofonbeskrivningarna och återställde instrumentfamiljen **bastuba** i en F-tubabeskrivning.


Stålpansektionen hade kortnamn med missvisande kommatecken och en Double Second-beskrivning som kunde tolkas som en stämning. De fullständiga svenska instrumentnamnen används nu konsekvent även i partiturförkortningarna, och ordlistan skiljer Double Tenor och Double Second från intervallnamn.


En kontroll av engelskt identiska kandidatsträngar i menyer, egenskaper och notation hittade inga säkra fel: träffarna var svenska ord med samma stavning, produktnamn, format, måttenheter eller etablerade facktermer. MIDI-egenskapen **tick/ticks** behölls som teknisk enhet. Varningar om upprepade notvärden i metriska modulationer och förkortningspunkter bedömdes i sitt sammanhang; inga ändringar behövdes i den här passeringen.


Ett filsystemsmeddelande saknade artikel: **när sökväg skapades** har rättats till **när en sökväg skapades**.


Konverteringsdialogerna språkgranskades i källkontext. *Score* blev **partitur** för den redigerbara filen, knappen som avbryter en avbrytning säger nu **Fortsätt konvertera**, och nästa åtgärd heter **Konvertera fler filer**. Varningarna om fil- och bildgränser följer samma konstruktion: **För många … har valts**. Båda katalogerna kompilerades med Qt `lrelease`; huvudkatalogens l10n-lint gav 0 fel och 57 varningar, svlang hittade inga anglicismer och konsekvenskontrollen gav 0 skillnader.


Guitar Pro-importens etikett *Free time* rättades till **Fri rytm**. Källhandboken beskriver detta som takter som spelas fritt i rytm och tempo, medan taktarten visas inom parentes. **Fri taktart** beskrev därför felaktigt själva taktarten. Källkontroll och QA-resultat finns i `free-time-import-review-qa.json`.


Tre tidslinjeetiketter för förflyttning av metarader rättades. **Flytta metaraden en plats uppåt/nedåt** ersätter den grammatiskt felaktiga formuleringen ”Flytta metarad en uppåt/nedåt”. Källan bekräftar att pilen byter plats på raden med den ovanför eller nedanför.


En kontroll av volta-inställningen i käll-QML rättade den ogrammatiska rubriken **I början av system, början av volta** till **När voltan börjar vid systemets början**. Rubriken förklarar nu villkoret för alternativen som placerar voltan efter eller på tonartsförtecknet.


Tidslinjens **Innehållsmeny** ändrades till **Snabbmeny**. Källkoden visar att detta är högerklicksmenyn, och **Snabbmeny** är den etablerade svenska termen som används i MuseScore och andra gränssnitt. Termen dokumenterades i ordlistan.


En kontroll av placeringsalternativen för taktstreck och takter rättade fyra grammatiska etiketter: **Mot taktstrecket**, **Mot takten** och **Till höger/vänster om taktstrecken**. De fyra ändrade formerna godkändes av Hunspell sv_SE. Se `barline-measure-placement-review-qa.json`.

En kontroll av gitarrens stilinställningar översatte rubriken **Bends** till **Gitarrböjningar**. Källan visar att sidan gäller gitarrens böjningsnotation. Termer som **System** och **Voltas** behölls enligt projektets ordlista.


Granskningen av gitarrens bend-inställningar hittade ett betydelsefel: **full bend** betecknar en böjning på en helton, inte ett “helt bend”. Etiketten heter nu **Benämning för heltonsbend**. Se `full-bend-meaning-review-qa.json`.


Granskade de sju etiketterna för metrisk modulation mot källans notvärden. Vänster- och högerleden stämmer; l10n-lints tre varningar om upprepade notnamn gäller avsiktliga likhetsuttryck. Inga ändringar behövdes. Se `metric-modulation-review-qa.json`.


I inställningen för notfärger ersattes den inkonsekventa formen **gitarr-bends** med **gitarrböjningar**, enligt källans GuitarBends-egenskap och projektets ordlista.


Två instrumentbeskrivningar rättades från **idag** till **i dag** enligt svensk stavning: C-trumpet och C-bastrumpet.


Cromorne-beskrivningen rättades efter källtexten: den handlar om ett franskt barockrörbladsinstrument med osäker identitet, inte osäkert ursprung. Se `cromorne-description-semantic-review-qa.json`.


Kontrollerade riktning och intervall i instrumentbeskrivningar som jämför register mellan instrument. Alla svenska upp-/nedangivelser stämmer med källan; det maskinella falsklarmet för **en helton över** är dokumenterat i `instrument-register-direction-review-qa.json`.


Cembalobeskrivningen rättades till **Strängarna knäpps** och **dynamiskt omfång**; de föregående formerna hade fel numerus respektive oprecis terminologi. Termerna lades till i ordlistan. Se `harpsichord-description-review-qa.json`.


Lutbeskrivningarnas stavning granskades mot angränsande körantal: **Tio-körig** rättades till **Tiokörig** i både beskrivningen och egenskapsetiketten, i linje med **sexkörig** och **åttakörig**. Namnet **ärkeluta** behölls; MIMO:s internationella instrumenttesaurus anger det som svensk term för *archlute*. QA finns i `lute-course-orthography-review-qa.json`.


Instrumentbeskrivningen för *English Horn* beskrev tidigare bara en oboe och utelämnade instrumentnamnet. Den inleds nu med **Engelskt horn i F**, följt av korrekt klingande läge. Namnet är verifierat i MIMO:s instrumenttesaurus. Se `english-horn-description-review-qa.json`.


Beskrivningen av dulcianens konstruktion rättades: borrningen är **invikt** inuti kroppen, inte bara svängd. Det beskriver den kompakta konstruktionen som källorna från Grinnell College och Piffaro anger. Se `dulcian-bore-description-review-qa.json`.


Dragspelsbeskrivningen förtydligades: **klaver** ersattes med **klaviatur**, och sidorna med tangenter/knappar beskrivs nu direkt. NE:s definition av ackordeon bekräftar att tangenter eller knappar sitter på var sida om bälgen. Se `accordion-description-review-qa.json`.


Ko-tsuzumi- och o-tsuzumi-beskrivningarna rättades: spelaren slår på det ena skinnet och spänner eller lossar linorna mellan skinnen för att ändra tonhöjd. Den tidigare texten påstod felaktigt att det andra skinnet pressas. Se `tsuzumi-playing-technique-review-qa.json`.


Två koreanska trumbeskrivningar förtydligades: **dubbla huvuden** ersattes med **skinn på båda sidor**, och sori-buken beskrivs nu direkt som en trumma som **ackompanjerar pansorisång**. Se `korean-buk-descriptions-review-qa.json`.


Elpianobeskrivningen preciserades: strängar, tungor eller **stämgafflar** förstärks elektriskt, och ett digitalpiano är inställt för att **efterlikna ett elpiano**. Det följer den svenska definitionen hos NE. Se `electric-piano-description-review-qa.json`.


Glasharmonika-beskrivningen rättades från den missvisande **tillverkas av** till en direkt beskrivning av instrumentets roterande glasskivor/skålar och hur man spelar på dem med fingrarna. Jämför Science Museum Groups instrumentbeskrivning. Se `glass-harmonica-description-review-qa.json`.


Pianobeskrivningen rättades så att **stort dynamiskt omfång** återger källan utan jämförelse. Pedalmeningen beskriver nu naturligt att den håller tonerna klingande. Se `piano-description-review-qa.json`.


Fem beskrivningar för mandola, oktavmandolin och mandocello rättades: **föregångare till mandolinen** antydde felaktigt historiskt ursprung. De beskriver nu instrumenten som **större instrument i mandolinfamiljen**; uppgifterna om oktavlägre stämning står kvar. Se `mandola-family-description-review-qa.json`.


Upprätt pianotext förtydligades med **instrumentet** som referent och utan onödigt kommatecken. Leksakspianotexten fick standardformen **i stället**, **mekanism** och renare meningsbyggnad. Se `piano-wording-review-qa.json`.


En gitarrbeskrivning lämnade den italienska noteringstermen **8va basso** oöversatt; den förklarar nu att G-klaven noteras en oktav över klingande tonhöjd. Cavaquinho-beskrivningarna använder nu båda **fyra strängar**. Se `guitar-description-consistency-review-qa.json`.


En terminologigenomgång rättade **appalachiskt hackbräde**: det blandade ihop den knäppta, bandförsedda Appalachian dulcimer-cittran med *hammered dulcimer*, som redan heter **hackbräde**. Etiketter och beskrivningar använder nu **appalachisk dulcimer** med böjda former; beskrivningarna behåller konstruktion, tabulatur/notradstyp och tonhöjd. MIMO:s föredragna svenska namn är den engelska formen, medan svensk specialisttext belägger den lokaliserade formen. Se `appalachian-dulcimer-terminology-review-qa.json`.

Den senaste kandidatrundan byggde om listan över engelska identiska mål och Hunspell-rapporterna från de aktuella TS-filerna. Granskningen bekräftade att bland annat *tapping* och *tin whistle* används i svensk gitarr- respektive instrumentkontext; dessa är dokumenterade facktermer, inte oavsiktligt kvarlämnade UI-översättningar. Kandidatlistan är inte ett felmått. Se `english-identical-and-hunspell-review-qa.json`.


En ny semantisk genomgång hittade flera konkreta fel i instrumenttexterna: cuícans spelpinne hade blivit en **stock**, barytonhornets och barytonens namn hade vänts på, och *concert pitch* hade återgetts otydligt som **klingande C** eller bara **klingande** i flera beskrivningar. Texterna rättades och samtliga förekomster av konserttonhöjd harmoniserades med MuseScores term **klingande tonhöjd**. Namn och spelmekanik kontrollerades mot Smithsonian, Science World och NE. Även altblockflöjten och sopranblockflöjten förtydligades. Se `baritone-cuica-recorder-semantic-review-qa.json`.


Nästa genomgång av instrumentbeskrivningarna återställde B♭-tonarten i basklarinettens jämförelse, behöll resonatorrören i xylofonbeskrivningen och rättade meningsbyggnad och otydliga formuleringar för fagott, vinglasinstrument och kalimba. Se `instrument-description-semantics-pass-2-qa.json`.


Kommandona för omskrivning av tonhöjder rättades från singular till plural i sex etiketter. Inställningen för kors- eller b-förtecken vid transponering fick tydligare svensk formulering. Se `pitch-respelling-labels-review-qa.json`.


Dialogen för ackordsymboler förklarar att funktionen konverterar symbolerna till noter. Rubrik, åtgärd och fältetikett använder nu samma konkreta term i stället för ”realisera”. Se `chord-symbol-conversion-labels-review-qa.json`.


De relativa tidsangivelserna fick rätt singular- och pluralform: **%n dag/vecka/månad sedan** respektive **%n dagar/veckor/månader sedan**. Årsformen kontrollerades också. Snapshot-diffar och ändringstal räknades om från katalogerna. Se `relative-time-plurals-review-qa.json`.


Pluralgranskningen hittade **Marker(s)** med pluralformen i både singular och plural. Den singulara etiketten är nu **Markör**, och pluralformen **Markörer**. Se `marker-plural-review-qa.json`.


Tupletarnas singular och plural var omkastade; MuseScores svenska handbok anger **N-ol** och **N-oler**. Singularformen av **flertaktspausintervall** hade också ett stavfel. Se `tuplet-and-rest-range-plurals-review-qa.json`.


Kategoriorden använder nu **artikulation/artikulationer**, i linje med musiktermen i ordlistan och MuseScores svenska ordlista. Pick scrape-riktningen heter **plektrumskrapning utåt**. Termerna lades till i ordlistan. Se `articulation-and-pick-scrape-review-qa.json`.


En inställning för bandmarkeringar utelämnade att de skulle visas inom parentes. Översättningen nämner nu både parenteserna och artikulationsmarkeringarna. Se `parenthesized-fret-mark-setting-review-qa.json`.

Den senaste genomgången omfattade onlineljud och SoundFonts: statusmeddelanden, renderingskvot, automatisk behandling och instruktionen i statusfältet. Formuleringarna använder nu konsekvent onlineljud, svensk klickinstruktion och tydligare kvotåterställning. Huvudkatalogens diff har räknats om från originalet till 1216 ändrade måltexter/1265 målformer; den fullständiga exakta-engelska kön innehåller 1438 kandidater och är inte en felräkning.

Bekräftelse- och feltexter granskades också: borttagning av instrument, återställning av arbetsyta, omstart efter MuseSounds-uppdatering och MP3-generering. Pluralformer och vad som faktiskt händer i åtgärden har förtydligats.

Terminologikontrollen fann att **ljudfont** är en etablerad svensk benämning. Kategorirubrikerna *SoundFonts* ändrades därför till **Ljudfonter**; SoundFont behålls i formatnamn. Termen lades till i ordlistan.

Gitarrobjektets ”låt klinga”-linje språkgranskades mot MuseScores svenska handbok. De fyra segmentformulären använder nu **segment av låt klinga-linje**.

Engelska och franska etiketter för *Laissez vibrer* granskades mot MuseScores svenska handbok. UI:t använder nu genomgående **Låt klinga** och **låt klinga-linje**, med segment beskrivna som segment av linjen; källspråkets pluralmarkering `(s)` har tagits bort.

Pluralformerna i båda TS-katalogerna har jämförts rad för rad. De lika former som återstår är svenska invariantformer, och ingen översättning behåller källans `(s)`-markering. Instrumentkatalogen saknar pluraliserade Qt-meddelanden. Aktuella l10n-lint 1.23.35-rapporter visar 0 fel, 32 varningar i huvudkatalogen och 241 i instrumentkatalogen.

Pluralgranskningen hittade och rättade böjningen **systemtext → systemtexter** i både gemen och versal form. Av 319 Qt-pluralmeddelanden återstår 107 med likadana svenska former; de har granskats som invariantord och fraser. Källans engelska `(s)`-markör finns inte kvar i någon målform.

Pluralgranskningen hittade också böjningsfelet **delvis bindebåge**. Det heter nu **partiell bindebåge / partiella bindebågar**; segmentetiketterna beskriver segment av en partiell bindebåge.

De partiella förlängningslinjerna har fått böjningen **partiell förlängningslinje / partiella förlängningslinjer** och en tydlig segmentfras. Volta pluraliseras som **voltas**, i linje med MuseScores svenska ordlista och handbok.

Segmentetiketten för crescendo-/diminuendopilar använder nu samma invariantform i singular och plural: **segment av crescendo-/diminuendopil**.

Senaste kontroll: l10n-lint 1.23.35 gav 0 fel (32 varningar i huvudkatalogen, 241 i instrumentkatalogen); svlang rapporterade 0 anglicismer och inga skillnader mellan katalogerna; Qt kompilerade 7425 respektive 3171 färdiga översättningar. Svenska TM- och FOSS-termträffar kontrollerades men generiska, kontextfria förslag åsidosattes där MuseScores handbok gav en tydligare term.


En kontroll av Reed Contrabass upptäckte att det franska namnet **Contrebasse à anche** hade lämnats kvar i instrumentnamnen och gruppetiketten; kortnamnet var också fransk-engelskt och svårtolkat. Namnen är nu **Rörblads-kontrabas**, **Rörbl. Kb.** och pluralformen **Rörblads-kontrabasar**. Instrumentets identitet kontrollerades mot MuseScore och museisamlingar. XML, Qt-kompilering och språkverktygen godkände katalogen. Se `instrument-reed-contrabass-name-review-qa.json`.


Fem gemshornbeskrivningar kallade instrumentet **karina** och lämnade ordet *horn* på engelska. De beskriver nu sopran-, alt-, tenor- och basgemshorn av djurhorn och anger rätt stämning och oktavrelation. Den svenska instrumenthistoriska litteraturen identifierar gemshornet som en flöjtliknande kärnspaltflöjt av djurhorn. Se `instrument-gemshorn-descriptions-review-qa.json`.


Dulcimerfamiljen hade en terminologiblandning mellan *Mountain dulcimer* och *Appalachian dulcimer*, och flera instrumentnamn stod kvar på engelska. Familjens namn och beskrivningar använder nu **appalachisk dulcimer** konsekvent, med baryton- och basvarianter. Den lokaliserade formen beläggs i svensk specialisttext; MIMO:s föredragna namn är Appalachian dulcimer. Noterad musik och tabulatur har också separata, tydliga etiketter. Se `instrument-appalachian-dulcimer-review-qa.json`.


Kategorin **Fifes** var översatt till det allmänna **Pipor**, trots att instrumentfamiljen avser fältpipor. Rubriken heter nu **Fältpipor**, i linje med instrumentnamnet **Fältpipa**. Se `instrument-fife-family-label-review-qa.json`.


Efter dulcimerändringen jämfördes TS-katalogens samtliga källfält med originalexporten. Granskningen fann och återställde 20 oavsiktligt ändrade källfält; efter återställning är alla 3 171 källor identiska med originalet. Svenska måltexter behölls, diffen räknades om från måltexterna och katalogen kompilerades på nytt. Se `instrument-ts-source-restoration-qa.json`.


Terminologikontrollen samordnade **konisk borrning** i skalmejebeskrivningarna och rättade dulciantexten: det är den koniska luftkanalen som viker tillbaka inuti kroppen. Formuleringen verifierades mot instrumentbeskrivningar från Grinnell och Piffaro. Se `instrument-bore-and-dulcian-terminology-review-qa.json`.


En kontroll av mikrotonala förtecken hittade böjningsfelet **förtecken höjd**. De berörda etiketterna använder nu **förtecken höjt** och konsekvent inledande versal i **B-förtecken/Korsförtecken**. Huvudkatalogens källor matchar originalexporten; alla 7 425 översättningar kompilerades. Se `microtonal-accidental-adjective-review-qa.json`.

Den senaste mikrotonala kontrollen rättade 28 etiketter: felböjningen **förtecken höjd** blev **förtecken höjt**, och inledande versaler samordnades i B-/korsförteckensfamiljerna. Termen **syntoniskt komma** kontrollerades mot LilyPonds musikordlista.
Uppföljningen hittade samma böjningsfel i tre närliggande etiketter för återställningstecken; samtliga använder nu **höjt**.
En fortsatt kontroll av mikrotonala symbolnamn lade till saknat **b-förtecken** i femkvartstonsetiketten, samordnade trekvartstoners korsetikett och förtydligade naturligt, b- och korsförtecken som motsvarande **en tempererad halvton**. Se `microtonal-accidental-labels-followup-qa.json`.


En fortsatt granskning av gitarrteknik och Unicode-skriftnamn samordnade **Standard-bend** och **Liten bend** med MuseScores svenska handbok. Nio namn på skriftsystem fick svenska CLDR-former, bland annat **Linjär A**, **Gunjalgondiska** och **Bassaiska vah**. Huvudkatalogen är giltig XML; l10n-lint gav 0 fel och 34 varningar, svlang hittade 0 anglicismer. Qt-kompilering kördes inte om i denna uppföljning. Se `guitar-bend-and-unicode-name-review-qa.json`.


En fortsatt granskning av gitarrteknik och Unicode-skriftnamn samordnade **Standard-bend** och **Liten bend** med MuseScores svenska handbok. Nio namn på skriftsystem fick svenska CLDR-former, bland annat **Linjär A**, **Gunjalgondiska** och **Bassaiska vah**. I instrumentkatalogen lokaliserades också två kortnamn för Orff-klockspel: **O. S. Klsp.** och **O. A. Klsp.** Huvudkatalogen och instrumentkatalogen är giltig XML; l10n-lint gav 0 fel och respektive 32/241 varningar, svlang hittade 0 anglicismer. Qt-kompilering kördes inte om i denna uppföljning. Se `guitar-bend-and-unicode-name-review-qa.json` och `orff-glockenspiel-short-name-review-qa.json`.


Konverteringsdialogens korta storleksmärke **%1 max** har ändrats till **Max %1**. Källkommentaren anger att `%1` redan innehåller storlek och enhet, exempelvis 20 MB, och de närliggande märkena använder redan ordföljden **Max %1 kombinerat** och **Max %1 sidor**. XML och l10n-lint är kontrollerade (0 fel, 34 varningar). Qt-kompilering kördes inte om. Se `conversion-max-badge-wording-review-qa.json`.


En genomgång av Unicode-skriftsystemens visningsnamn rättade 36 etiketter enligt svenska CLDR, bland annat **Gurmukhiska**, **Kanaresiska**, **Singalesiska**, **Burmesiska**, **Rong**, **Brami**, **Gammaltamilska** och **Adlamiska**. Fristående UI-etiketter har inledande versal. En tidigare felstavning, *Oi Chiki*, rättades till **Ol-chiki**. Alla 7 425 källfält är oförändrade mot snapshoten. l10n-lint gav 0 fel och 34 varningar, svlang 0 anglicismer; Hunspell flaggade 28 specialistnamn som verifierades mot CLDR. Qt-kompilering kördes inte om. Se `unicode-script-display-name-review-qa.json`.


Pluralgranskningen hittade sex missvisande etiketter: *breath* betecknar här ett andningstecken, inte andning, och gitarrens *hold* är en hållinje. Termerna och pluralformerna har rättats; *segment* har samma form i singular och plural. XML, källtexttrohet och lint har kontrollerats. Se `breath-and-guitar-bend-hold-plural-review-qa.json`.


En kontroll av egenskapsnamnen för klammerns ändpunkter rättade de grammatiskt ofullständiga formerna *klammer startförskjutning* och *klammer slutförskjutning* till **klammerns startpunktsförskjutning** och **klammerns slutpunktsförskjutning**. Namnen stämmer med MuseScores P1/P2-egenskaper. Se `bracket-property-offset-review-qa.json`.


En stavningskontroll hittade *Marschtenortummor*, som saknade ett r i en instrumentbeskrivning. Formen rättades till **Marschtenortrummor**. Samtidigt rättades det inkonsekventa *Sopran-metallofon* till **sopranmetallofon** och Orff-metallofonernas namn samordnades: **Orff-sopranmetallofon**, **Orff-altmetallofon** och **Orff-basmetallofon**. Se `instrument-spelling-and-orff-metallophone-review-qa.json`.


En kontroll av sarrusofonfamiljens oktavbeskrivningar rättade fem felstavade former av instrumentnamnet. Namnen i beskrivningarna följer nu samma svenska stavning som instrumentlistan: **sarrusofon**. Se `sarrusophone-description-spelling-review-qa.json`.


En kontroll av instrumentfamiljen *Hichikiris* hittade en felstavning och engelsk pluralform i den svenska kategorietiketten. Den använder nu **Hichiriki**, den svenska föredragna termen i MIMO:s instrumenttesaurus. Se `hichiriki-family-label-review-qa.json`.


`musescore-reviewed.tmx` innehåller 1 964 ändrade meddelanden (2 042 översättningsenheter) mot Transifex-snapshoten. Den bevarar katalog, Qt-kontext och kommentar. 78 meddelanden med pluralformer har separata TMX-poster för singular och plural; 12 oförändrade motparter ingår för att bevara kompletta pluralpar. Oförändrade meddelanden och `sv_SE` ingår inte. TMX-förslag ska alltid kontrolleras i den nya källkontexten. Se `musescore-reviewed-tmx-qa.json`.


En kontroll av relativa tonhöjdsbeskrivningar för chalumeaufamiljen rättade fem engelska registerhänvisningar till katalogens svenska namn: **altchalumeaun**, **tenorchalumeaun** och **sopranchalumeaun**. NE anger *chalumeau* som en-ord och belägger formen *chalumeaun*. Se `chalumeau-register-compounds-review-qa.json`.


Två årtalsintervall i upphovsrättstexterna använder nu tankstreck enligt svensk typografi: **1999–2026** och **2004–2021**. Båda lades till i den granskade diffen och TMX-minnet. Se `copyright-year-range-review-qa.json`.


Granskningen rättade också böjningen i tio mikrotonala symbolnamn: **11 stora diesis**, **25 små diesis** och **35 mellanstora diesis**. Diesis är en svensk musikterm för ett litet intervall; se `diesis-adjective-agreement-review-qa.json` och ordlistan.

En omgång källtrohetskontroller återställde jämförelsen ”en oktav lägre än mandolinen” i oktavmandolinens beskrivning, preciserade standardmandolan i mandocellons beskrivning och återställde uppgiften om flera namn för appalachisk dulcimer. Ändringarna finns i TMX och instrumentordlistan. En separat granskning klassificerade samtliga 271 kvarvarande l10n-lintvarningar i de två svenska katalogerna; inga av dem visade sig vara översättningsfel. Se `mandola-family-description-review-qa.json`, `appalachian-dulcimer-terminology-review-qa.json` och `lint-warning-audit.json`.


En kontroll av symbolnamnen och de fyra relaterade åtgärdstexterna lokaliserade den äldre musiktermen **Shake** till **Drill** och **Shake (Muffat)** till **Drill (Muffat)**. Muffats namn står kvar för att skilja symbolen från andra drillar. Kandidatlistan för identiska engelska måltexter, TMX och ordlistan uppdaterades. Se `shake-ornament-terminology-review-qa.json`.

En klarinettbeskrivning förtydligades: instrumentet heter **Sopranklarinett** i katalogen, men G-varianten är en sopraninoklarinett. Granskningen följer källans uttryckliga ”despite the name”. TMX och ordlistan uppdaterades. Se `instrument-soprano-clarinet-description-review-qa.json`.

En uppföljande kontroll gick igenom kvarvarande flerradiga oförändrade käll-/målsträngar och l10n-lint-varningarna. Den fullständiga varningsklassningen finns i `lint-warning-audit.json`; den här kontrollen verifierade rapporterna igen och följde upp dubblett- och interpunktionsvarningarna. Träffarna är egennamn eller etablerade latinska/franska notations- och instrumentnamn; varningarna beror på förkortningar, notationsformler eller naturlig svensk interpunktion. Inga ytterligare mål behövde ändras. Se `unchanged-multiterm-and-lint-review-20261207.json`.

En källtextstyrd genomgång förbättrade två längre hjälptexter: instruktionen för MuseSounds Manager och anvisningen om taggar och metadata. Kommandot `$:tag:` bevarades exakt. Ändringarna är med i huvudkatalogens diff och TMX. Se `long-help-copy-review-qa-20261207.json`.

En kontroll av konverteringsvyn rättade betygsknappen **Dåliga** till **Dålig** och ersatte direktöversättningen ”dålig internetanslutning” med **problem med internetanslutningen**. Se `playback-connectivity-and-rating-review-qa-20261207.json`.

En terminologigenomgång hittade en kvarvarande avvikelse i inspektören: **Auto-placera** är nu **Automatisk placering**, samma term som används för övriga autoplace-inställningar och åtgärder. Se `auto-place-terminology-review-20261207.json`.

En uppföljning av Hunspell-listan tog bort den inaktuella träffen *auto-placera* efter terminologirättelsen. Flera andra kontrollord visade sig bero på Qt-genvägsmarkören `&`; **ackolad** verifierades som en etablerad svensk musikterm. Se `hunspell-candidate-followup-review-20261207.json`.

En terminologigenomgång ändrade **Avsynkroniserad färg** till **Färg för osynkroniserade objekt**. Inställningen gäller objekt i en stämma vars egenskaper inte längre är synkroniserade med partituret. Termen *desynchronized* lades också till i ordlistan. Se `desynchronized-color-terminology-review-20261207.json`.

Unicode-skriftnamnen **Syloti Nagri** och **Zanabazar Square** rättades efter kontroll mot Unicode. I det senare fallet rättar svensktexten även ett stavfel i den engelska källsträngen; källfilen har inte ändrats. Båda namnen dokumenterades i ordlistan. Se `unicode-script-name-review-20261207.json`.

Den synliga etiketten **DevTools** fick den fullständiga svenska formen **Utvecklarverktyg** i stället för den svårtolkade förkortningen ”UtvVerktyg”. Termen lades till i ordlistan. Se `devtools-label-review-20261207.json`.

Handklockstekniken *Ring touch* använder nu sitt etablerade facknamn i stället för den svårtolkade nybildningen **Snuddringning**. Ordlistan beskriver hur tekniken utförs. Se `ring-touch-terminology-review-20261207.json`.

Egenskapsetiketten **autostorlek ram** rättades till **automatisk ramstorlek**, med naturlig svensk ordföljd. Termen lades till i ordlistan. Se `autosize-frame-word-order-review-20261207.json`.

Latest terminology follow-up: `sforzando-dynamic-label-review-20261207.json` records the hyphenation review for the Italian dynamic labels.

Den senaste Hunspell-uppföljningen tog bort två inaktuella kandidater efter att de italienska dynamiktermerna fått tillbaka sina bindestreck. TMX-filen byggdes om från katalogdiffarna med unika ID:n per målform och bevarad kommentar/formidentitet. Se `hunspell-sforzando-candidates-refresh-20261207.json` och `musescore-reviewed-tmx-qa.json`.

Den senaste QA-körningen kompilerade om båda Qt-katalogerna, kontrollerade l10n-lint och svlang för båda och verifierade att de bindestrecksförsedda italienska dynamiktermerna godtas av Hunspell sv_SE.

En inspectorbeskrivning för layouten rättades från den onaturliga formen ”valt system eller valda system” till **Håll ihop takterna i valda system så att de inte flyttas till nästa.** Formuleringen beskriver samma layoutbeteende utan snedstreckskonstruktion. Se `keep-measures-same-system-wording-review-20261207.json`.

Den engelska förkortningen **Tab. ukulele** i listan över notsystemstyper översattes till **Ukuleletabulatur**. Termen lades till i ordlistan; Hunspell godkänner den och svlang delar den som *ukulele + tabulatur*. Se `ukulele-tablature-staff-label-review-20261207.json`.

En inställning för MIDI 2.0 använder nu den naturligare formuleringen **Skapa MIDI 2.0-utdata om mottagaren har stöd för det.** Ordet *MIDI-utdata* följer svensk teknisk dokumentation. Se `midi-output-wording-review-20261207.json`.

De två kommandona för solfjäderbalkar använder nu samma verbform som motsvarande egenskapsval och infoga-kommandon: **Solfjäderbalk, accelerera/decelerera**. *Decelerera* är belagt med betydelsen ”minska hastigheten” i Bonniers svenska ordbok och har lagts till i Hunspell-sv; ordformen godtas nu av ordlistan. Se `feathered-beam-action-verb-review-20261207.json`.

Etiketten för att återställa inställningen Följ notradens storlek har justerats så att den använder samma benämning som själva reglaget.

Kryssrutan för transponering i länkade tabulaturnotrader har omformulerats efter handbokens beskrivning av hur inställningen påverkar stämmorna.

Instrumentbeskrivningarnas fristående fraser om stämning har fogats ihop med instrumentbeskrivningen och skrivits om så att de fungerar som idiomatisk svensk text.


En källkontroll av instrumentfamiljen **Duduks** valde **Dudukar** efter att ha jämfört svenska belägg för både *dudukar* och *duduker*. Hunspell godkänner pluralvarianterna och deras böjningar. Se `duduk-plural-review-qa-20261207.json`.


En kontroll mot svenska fackkällor rättade instrumentfamiljen *Ophicleides* från det felstavade *Ofekleider* till **Ofikleider**. NE och Sveriges Radio belägger grundformen **ofikleid**.


Termlistan `musescore-terminology.csv` kompletterades med **duduk** och **ofikleid**. Katalogen använder nu **Dudukar** i familjeetiketten och **Ofikleider** för *Ophicleides*; formerna har kontrollerats mot termlistan och Hunspell.


Familjeetiketten **Pipas** heter nu **Pipor**. SAOB anger pluralformen *pipor*, och den svenska källtexten använder *pipa* om det kinesiska stränginstrumentet. Termen har lagts till i MuseScore-listan och kontrollerats mot båda Hunspell-ordlistorna.


En kontroll av familjeetiketterna fann att *Ouds* var felpluraliserat som *Oudar*. Det står nu **Ouder**, enligt svensk böjningsdata. Formen **Didgeridooer** är belagd i svensk ordlista och har behållits. Båda instrumentorden och böjningarna finns nu i Hunspell och termlistan.

En fortsatt kontroll av Cimbassofamiljens plural bekräftade **Cimbassor**. Formen är svensk böjning enligt mönstret *cembalo–cembalor*; katalogetiketten var redan korrekt. Böjningsformerna har lagts till i Hunspell och den granskade pluraletiketten i TMX-minnet. Se `cimbasso-family-label-review-qa-20261207.json`.

Familjeetiketten **Guzheng** står nu i nollplural. En svensk källa använder *ett bärbart guzheng*, så pluralen följer neutrumord som slutar på konsonant. Den tidigare formen **Guzhenger** ändrades. Se `guzheng-family-zero-plural-review-qa-20261207.json`.

MIMO:s svenska instrumenttesaurus bekräftar **Ajaeng** som instrumentnamn. Källorna räcker inte för att fastställa svensk genus- eller pluralböjning, så familjeetiketten använder det kanoniska namnet **Ajaeng** i stället för den obelagda formen *Ajaenger*. Stavningen finns i Hunspell och termlistan. Se `ajaeng-family-label-review-qa-20261207.json`.

Granskningen bekräftade också de befintliga familjeetiketterna **Bongos** och **Congas**: MIMO listar Bongos som svensk term och *conga* böjs *congas* på svenska. Båda finns nu i terminologilistan och TMX-minnet. Se `bongo-conga-family-label-review-qa-20261207.json`.

**Gayageum** och **Yangqin** använder nu sina kanoniska instrumentnamn som familjeetiketter. MIMO:s svenska instrumenttesaurus anger dessa former; jag hittade inget belägg för pluralböjningarna *Gayageumer* eller *Yangqiner*. Se `yangqin-gayageum-family-label-review-qa-20261207.json`.


Hunspell-kandidatlistorna för huvudkatalogen, instrumentkatalogen och den sammanslagna katalogen har räknats om från aktuella översättningar och kontrollerats mot svenskordlistan. 29 ord som Hunspell nu godtar och ytterligare poster som inte längre förekommer i katalogerna har tagits bort. De uppdaterade listorna innehåller 796 kandidater i huvudkatalogen, 794 i instrumentkatalogen och 1 581 sammanlagt. I den senaste instrumentbeskrivningsgranskningen lades de godkända formerna *basflygelhorn* och *polkaband* till i Hunspell och togs bort ur kandidatreportrapporterna. Kvarvarande poster finns i aktuell text och är fortfarande okända för ordlistan; de behöver bedömas i sitt sammanhang. Se `hunspell-candidate-refresh-20261207.json`.

En kontroll av skriptnamnen i Unicode-paletterna ändrade **Ugaritisk** till **Ugaritiska**. Unicode CLDR:s svenska språkdata, den allmänna FOSS-termbanken och Inkscape-, LibreOffice- och GNOME-minnena bekräftar formen. Termen lades till i MuseScore-ordlistan, Hunspell och den granskade TMX-filen. Kandidatrapporterna synkades också med den uppdaterade katalogen och ordlistan. Se `ugaritic-script-name-review-qa-20261207.json`.

Unicodeetiketten **Fornpermisk** rättades till **Fornpermiska**. Unicode CLDR:s svenska språkdata, FOSS-termbanken och Inkscape-, LibreOffice- och GNOME-minnena använder samma form. Hunspell godkänner den med den befintliga adjektivböjningen. Se `old-permic-script-name-review-qa-20261207.json`.

En fortsatt kontroll av Unicode-skriptnamn rättade **Gotisk** till **Gotiska**, **Samariska** till **Samaritiska**, **Gammal sydarabiska** till **Fornsydarabiska** och **Gammal nordarabiska** till **Fornnordarabiska**. Unicode CLDR 48:s svenska namnlista bekräftar formerna. De har lagts till i termbanken och den granskade TMX-filen. Se `unicode-script-name-cldr-review-20261207.json`.

Unicode CLDR-granskningen rättade också **Palmyriska** till **Palmyreniska**, **Meroitisk kursivskrift** till **Kursiv-meroitiska**, **Inskriftpahlaviska** till **Tidig pahlavi**, **Psaltarpahlaviska** till **Psaltaren-pahlavi** och **Inskriftspartiska** till **Tidig parthianska**. De svenska CLDR-formerna har lagts till i termbanken och TMX-minnet.

En jämförelse mot alla matchande skriptnamn i CLDR 48 rättade också **Syrianska** till **Syriska**, **Kanadensisk urfolksstavelseskrift** till **Kanadensiska stavelsetecken**, **Runskrift** till **Runor**, **Ny Tai Lue** till **Tai Lue**, **Buginska** till **Buginesiska**, **Kayan Li** till **Kaya Li**, **Javanesiska** till **Javanska**, **Tai Vet** till **Tai Viet**, **Lyciska** till **Lykiska**, **Kaukasisk albanska** till **Kaukasiska albanska**, **Kejserlig arameiska** till **Imperisk arameiska**, **Manikeiska** till **Manikeanska**, **Fornsogdiska** till **Gammalsogdiska**, **Chorasmiska** till **Khwarezmiska** och **Anatoliska hieroglyfer** till **Hittitiska hieroglyfer**.

Hunspell-sv har också kompletterats med de 19 skriptformsdelar som ordlistan saknade; **Li** var redan godkänt som egennamn. Alla 31 former som förekommer i de 24 CLDR-granskade etiketterna godkänns nu i både huvudordlistan och den utökade ordlistan.


Tre instrumentbeskrivningar rättades efter källgranskning: Fiscorn använder nu den belagda termen **basflygelhorn**, och Fiscorn-, Kuhlohorn- och sågbeskrivningarna har rätt participform i svenskan. Hunspell-sv har kompletterats med **basflygelhorn** och **polkaband**. Den uppdaterade TMX-filen innehåller 1 986 unika översättningsenheter. Se `instrument-description-participle-review-qa-20261207.json` och `hunspell-candidate-refresh-followup-20261207.json`.

Termen **ackolad** är nu också täckt i Hunspell-sv med böjningarna *ackoladen*, *ackoladens*, *ackolader*, *ackoladers*, *ackoladerna*, *ackoladernas* och *ackolads*. Det är borttaget ur samtliga tre MuseScore-kandidatreportrar. Se `ackolad-hunspell-review-qa-20261207.json`.

**Gambafamilj** is now included in both Hunspell-sv dictionaries with its standard inflections. Swedish reference and music texts use *gambafamiljen* for the viola da gamba family; its false positive was removed from the instrument and combined candidate inventories. See `gambafamilj-hunspell-review-qa-20261207.json`.

**Appalachisk** är belagt svenskt för instrumentbeskrivningen *appalachisk dulcimer*. Adjektivet och dess böjningar finns nu i båda Hunspell-ordlistorna; den falska stavningsflaggan är borttagen från instrument- och samlingsrapporten. Se `appalachisk-hunspell-review-qa-20261207.json`.

**Dulcimer** behålls som instrumentnamn eftersom svenska musiktexter använder formen för Appalachian dulcimer. Ordet och formerna *dulcimern* och *dulcimers* finns nu i båda Hunspell-ordlistorna; den felaktiga kandidatflaggan är borttagen. Se `dulcimer-hunspell-review-qa-20261207.json`.

**Dizi** behålls som instrumentnamn; svenska flöjtinstruktioner använder formen *bambuflöjt dizi*. Namnet är nu tillagt i båda Hunspell-ordlistorna och borttaget från instrument- och samlingsrapporternas stavningskandidater. Se `dizi-hunspell-review-qa-20261207.json`.

**Arco** är den etablerade spelanvisningen för stråkspel i svensk musiknotation. Ordet finns nu i båda Hunspell-ordlistorna och är borttaget från instrument- och samlingsrapporternas stavningskandidater. Se `arco-hunspell-review-qa-20261207.json`.

Dudukbeskrivningarna för F, E och D har samordnats med de övriga stämningarna: *gjort av aprikosträ* ändrades till **tillverkat av aprikosträ**. De tre TMX-segmenten uppdaterades också. Se `duduk-apricot-wording-consistency-review-qa-20261207.json`.


The Transifex translation memory had two legacy **Tio-körig** targets. Both now use **Tiokörig**, matching the active catalog and Swedish compound spelling. See `tenor-lute-course-compound-review-qa-20261207.json`.


Hunspell-sv now recognizes **prydnadsnot**, **notflagga** and **nothuvud** with their forms. The terminology list includes *grace note → prydnadsnot*, and the three MuseScore Hunspell candidate inventories were refreshed. See `notation-terms-hunspell-review-qa-20261207.json`.


The microtonal accidental labels now use Hunspell-recognized forms of **syntonisk**. The seven numeric note-value labels ending in **-delsnot** are accepted as complete labels; *delsnot* alone remains rejected. The candidate reports were refreshed. See `microtonal-note-terms-hunspell-review-20261207.json`.


A source-led label pass restored the abbreviation period in eleven tab-staff type labels and replaced seven abbreviated bass long/track names with **Femsträngad elbas** or **Sexsträngad elbas**. Both reviewed TMX memories were updated; l10n-lint reports 0 errors (32 main-catalog warnings and 239 instrument-catalog warnings). See `string-abbreviation-and-bass-label-review-qa-20261207.json`.

The four ocarina families now use Hunspell-recognized Swedish compounds: **sopranokarina**, **altokarina**, **tenorokarina** and **basokarina**, with regular definite and plural forms. The accepted terms were removed from the instrument and combined spelling-candidate inventories. See `ocarina-family-hunspell-review-qa-20261207.json`.

Etiketten **Alt. brevis** har blivit **Alternativ brevis** i nothuvudsgruppen. Den svenska handboken belägger *brevis* som notvärde; förkortningen har skrivits ut för att göra etiketten svensk och tydlig. Termen finns i MuseScore-ordlistan och hunspell-sv godkänner nu *brevis* i båda ordböckerna. l10n-lint: 0 fel och 32 befintliga varningar; Qt kompilerade 7 425 färdiga översättningar. Se `alt-brevis-label-review-qa-20261207.json`.

En särskild kontroll av notnamnen bekräftade att `sv` använder modern svensk notering: **B** och **B♭** ska därför stå kvar. H/B-bytet hör till den separata valbara stilen *Tyska notnamn*. Ingen katalogsträng ändrades. Se `note-name-convention-review-qa-20261207.json`.


En terminologigenomgång av violin-, viola-, violoncell- och kontrabasernas kortnamn ersatte engelska eller inkonsekventa former med svenska katalogförkortningar: **Vl**, **Vla**, **Vlc** och **Kb**. Pluralformerna följer samma förkortningar. Ändringarna är med i snapshotdiffen och den granskade TMX-filen. Se `instrument-shortname-abbreviation-review-qa-20261207.json`.

*Uppdatering 2026-12-07:* Senaste l10n-lint-körningen gav 0 fel, 32 varningar i huvudkatalogen och 241 i instrumentkatalogen. Informationsnivåns automatiska signaler redovisas separat från varningarna.


En kontroll av import- och exportfiltrens experimentalmarkeringar tydliggjorde att de beskriver experimentellt stöd i MuseScore. Nio etiketter använder nu **(med experimentellt stöd)**. Ändringarna är noterade i `experimental-file-format-support-review-20261207.json` och finns i båda TMX-minnena.


En kontextkontroll av MIDI-enhetsinställningarna ändrade **MIDI input** till **MIDI-ingång**. Ordlistan skiljer nu mellan portarna **MIDI-ingång/MIDI-utgång** och dataåtgärderna **MIDI-inmatning/MIDI-utdata**. Se `midi-port-terminology-review-20261207.json`.


Den engelskspråkiga trumetiketten *High Q* är ett standardnamn i General MIDI:s trumljudskarta för notnummer 27 och behålls därför. Den har tagits bort från granskningskön; se `high-q-general-midi-label-review-20261208.json`.

I den svenska GM-trumljudskartan behölls även *Vibraslap*, *Cabasa*, *Maracas*, *Claves* och *Shaker*: svenska fack-, referens- och tillverkarkällor använder dessa etablerade instrumentnamn. De finns nu i ordlistan och har tagits bort från granskningskön. Se `swedish-percussion-standard-names-review-20261208.json`.

De två identiska *Hammer-on/pull-off*-etiketterna i åtgärds- och inspektörsvyn behölls. Svenska gitarrkällor använder termerna och anger att etablerade svenska motsvarigheter saknas. Se `hammer-on-pull-off-swedish-usage-review-20261208.json`.

De två *Dip*-etiketterna och de två *Scoop*-etiketterna för svajarmseffekter fick beskrivande svenska namn enligt källkommentarerna: **Sänkning och återgång med svajarm** respektive **Glidning uppåt med svajarm**. *Pre-bend* behölls eftersom svenska gitarrkällor saknar en etablerad svensk motsvarighet. Uppdaterade även ordlista, diff och TMX. Se `tremolo-bar-gestures-localization-review-20261208.json`.

Vid språkkontrollen ersattes den sällsynta formen *uppglidning* med **glidning uppåt**, som används i den svenska MuseScore-handboken och godkänns av svlang och Hunspell-sv.

Vid varningsgranskningen rättades två saknade betydelsedelar: “better” i hjälpen om typsnittets stil och “system” i inspektörens text om att hålla takter ihop. Katalogen lintades om: 0 fel och 32 varningar. Se `lint-warning-content-fixes-20261208.json`.

I gitarrnoteringens symbolnamn behölls *Slap* och *Pop*, som svensk bas- och gitarrfacktext använder. De redan befintliga ordlisteposterna utökades med notationskontexten utan att skapa dubbletter. Se `slap-pop-guitar-notation-review-20261208.json`.


Granskningen av handklockstekniken *Ring touch* bekräftade att det etablerade facknamnet ska behållas: ingen tillförlitlig svensk motsvarighet hittades. Strängen har tagits bort ur den aktuella exakt-engelska kön; katalogtext och befintlig ordlistepost behövde inte ändras. Se `ring-touch-handbell-term-review-20261208.json`.


En genomgång av sex egenskapsnamn i notgraveringen rättade stavfelet **nummertp**, översatte *staves distance* som **notradsavstånd** och korrigerade svensk ordföljd och böjning i fem andra etiketter. Ordlistan, diffen och TMX-minnet uppdaterades. En tidigare granskad TMX-post för **Revision** lades också tillbaka. l10n-lint: 0 fel och 32 oförändrade varningar; svlang: 10/10. Se `property-name-inflection-review-20261208.json`.


## Arkivuppdatering 2026-12-08

Arkivkatalogerna uppdaterades mot de svenska `sv`-katalogerna. PO-granskningen `musescore-recent-review-2026-12-08.po` innehåller 41 poster: 35 ändrade mål i huvudkatalogen och sex instrumentförkortningar som stämts av mot termgranskningen. Termlistan innehåller nu 365 termer.

Unicodeblocket `Dingbats` i specialteckenpaletten fick den svenska etiketten **Dingbat-tecken**, belagd i svensk CLDR 48. Den finns i ordlistan, PO-granskningen och TMX-minnet.

De aktuella snapshotdiffarna innehåller 1 965 ändrade meddelanden och 2 031 ändrade målformer. TMX-filen har 2 043 unika enheter; 12 oförändrade pluralmotparter behölls för kompletta pluralpar. Exakt-matchningskön omfattar 1 371 kandidater (697 huvudkatalog, 674 instrumentkatalog); de är granskningskandidater, inte automatiskt fel.

Kontroll: l10n-lint 0 fel (32 varningar i huvudkatalogen, 241 i instrumentkatalogen); Qt kompilerade 7 425 respektive 3 171 färdiga översättningar; PO-granskningsfilen passerar `msgfmt --check` och dess 41 poster matchar katalogerna. Svlang hittar tre egennamn/produktnamn i huvudkatalogen och inga anglicismer i instrumentkatalogen. Inga `sv_SE`- eller obsolete-strängar ändrades. Se `musescore-review-refresh-2026-12-08.json`.
