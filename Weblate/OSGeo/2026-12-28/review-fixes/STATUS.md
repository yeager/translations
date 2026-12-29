# OSGeo – kompletterande granskning

2026-12-28. Rättade geografiska objekt som felaktigt kallats funktioner i GRASS, PostGIS och OSGeoLive. GRASS: 63 + 142 + 32 rättningar i huvudkomponenterna och samma källmatchade rättningar i vardera 8.5 och 8.6. PostGIS Manual: 10 rättningar. OSGeoLive: en vardera i naturalearth_overview och pygeoapi_quickstart. Inga nya översättningar i denna omgång.

Alla ändrade strängar återlästes och jämfördes med serverfilerna. msgfmt godkände samtliga tio GRASS/PostGIS-serverfiler. l10n-lint kördes utan --gtk och gav 0 fel för dessa filer, med kvarvarande varningar. Hunspell sv_SE kontrollerade deltan, där bland annat namn, tekniska identifierare och sammansättningar gav träffar. OSGeoLive-deltan kontrollerades med msgfmt och l10n-lint.

Fullständig manuell radgranskning av äldre översättningar återstår. Weblates kontrollmarkeringar kvarstår och omfattar även tekniska namn och markup. Redmarkerade projekt har lämnats orörda enligt tidigare instruktion.

DigiAgriApp Server: 132 felaktiga platshållare rättades och återlästes exakt från Weblate. Importen rapporterade 55 uppdaterade och 77 överhoppade, samtliga 132 matchar efteråt. msgfmt för hela serverfilen rapporterar sju fel för bokstavliga procenttecken i strängar flaggade python-format. Källans formatflaggor behöver utredas innan dessa kan valideras. Fullständig manuell granskning återstår.

Källkontroll av procentvarningarna: src/report/pdf.py använder ”% of plants” och ”% of fruits” som fristående tabellrubriker utan %-interpolering. De två svenska rubrikerna är därför oförändrade med vanligt procenttecken. De sju msgfmt-felen gäller felaktiga python-format-flaggor i källkatalogen. Källprojektet behöver korrigera flaggorna. l10n-lint tolkar dessutom två procenttecken som formatdirektiv. Detta kvarstår som blockerare för helt ren fullfilskontroll.

Ytterligare fyra DigiAgriApp-rättningar av GIS-begreppet features skickades och verifierades mot servern.

Ytterligare elva DigiAgriApp-rättningar av plant (planta) skickades och återlästes. Källkoden använder begreppet för enskilda plantor.

Två rättningar av Thesis till försöksled skickades och verifierades mot serverfilen.

DigiAgriApp Server: ytterligare radgenomgång av katalogens 995 aktiva strängar. 106 rättningar, inga nya strängar. Weblate uppdaterade 106; samtliga överensstämmer med återläst fil. Delta godkändes av msgfmt och l10n-lint (0 fel). Fullfilens två lintfel gäller bokstavliga procenttecken och dess sju formatflaggor behöver korrigeras i källan. Teknisk text, kodidentifierare och egennamn ger stavningsundantag.

DigiAgriApp QGIS plugin: 135 rader genomgångna, 14 rättningar uppladdade och återlästa utan avvikelse. lrelease6 godkände helfil och delta. l10n-lint gav 0 fel.

DigiAgriApp App: 444 strängar genomgångna, 81 rättade. Weblate rapporterade 81 uppdateringar och samtliga jämfördes med återläst fil. JSON och ICU-platshållare kontrollerade, l10n-lint 0 fel. Plantor, försöksled och mätningar används konsekvent.

OSGeoLive: QGIS overview (50 strängar), 52nSOS overview (62) och GDAL overview granskades för terminologi och språkfel. 19 rättningar skickades. 52nSOS (5) och GDAL (1) återlästes exakt. QGIS rapporterade 13 uppdateringar, men nedladdningen från Weblate har hittills inte fungerat i webbläsaren. Fullständig återläsning av QGIS återstår. En tidigare import av 52nSOS till fel komponent hittade inga strängar och ändrade ingenting. Övriga OSGeoLive-kataloger och övriga projekt kräver fortsatt radgranskning.

OSGeoLive: QGIS och ytterligare sex översikter (GRASS, PostGIS, pgRouting, MapServer, GEOS och GeoServer) återlästa via Weblates sökning. Senaste sex översikter: 24 rättningar, inga nya. 22 sökningar samt två GRASS-rättningar verifierade. msgfmt godkände deltan och l10n-lint gav 0 fel. Fullständig radgranskning av återstående filer pågår.

OSGeoLive: JTS, GeoExt, R, OTB, OpenLayers och GeoMoose, 39 rättningar. Weblate rapporterade 6, 8, 3, 3, 8 respektive 6 uppdateringar; övriga hoppades över. En ändrad text per komponent återfunnen i Weblate. msgfmt och l10n-lint godkände samtliga deltan (0 fel). Fullständig serverjämförelse av dessa deltan återstår.

OSGeoLive: omgång 6 omfattar 32 rättningar i sex översikter, omgång 7 omfattar 34 i sex. Samtliga importerade, en söktext per komponent återfunnen. msgfmt godkände deltan. l10n-lint gav 0 fel. En felaktigt ändrad URL i actinia korrigerades och skickades om. Fullständig serverjämförelse återstår.

OSGeoLive: omgång 8, Leaflet och MapBender skickade. MapCache-importens svar blockerades av Cloudflare och måste verifieras. Omgång 9–12 samt återstående delar av 8 finns i pending-osgeolive och är ännu inte skickade. API svarar 403.

Lokalt: översikter i omgång 9–12 och snabbstartsdeltan i pending-osgeolive. Kontroll av källtext mot ändrade rader fann utelämnat innehåll, som nu återställts lokalt. Två redan importerade översiktsrättningar behöver följdimport (doc-correction). Egen kontroll av URL:er, kodliteraler, substitutionsvariabler, RST-roller och siffror ger inga oförklarade avvikelser i deltan. Fullständig radgranskning och serververifiering återstår. Cloudflare visar fortfarande säkerhetsverifiering; MapCache-importens utfall är okänt.

Fortsatt lokal granskning: PostGIS 10 rättningar och GRASS wxGUI 19 rättningar av GIS-begreppet feature. msgfmt godkändes med befintlig rubrikvarning, l10n-lint 0 fel och 0 varningar. Deltan väntar på Weblate. Säkerhetsverifieringen visar fortfarande Cloudflare.

Lokal granskning: GRASS modules, 156 ändrade strängar om vektorobjekt och tillhörande språkfel. Hela filen och deltat klarade msgfmt och l10n-lint (0 fel, 76 befintliga och nya varningar i helfilen). Deltats printf-platshållare jämförda. Stavningskontrollen på PO-format ger även kod och engelska källtexter; dessa behöver filtreras vid slutkontrollen. PostGIS manual: kumulativt delta 18 ändringar, msgfmt och l10n-lint 0 fel. Båda väntar på Weblate.

GRASS modules: delta korrigerat till 154 aktiva poster. Två utgångna poster utelämnade. Samtliga tre fuzzy-poster i helfilen är utgångna. Deltat jämfört med aktiva serverposter.

OSGeoLive: fem komponenter har fått ytterligare 11 lokala rättningar av geografiska objekt, OGC-standardnamn och kontext. msgfmt och l10n-lint godkände deltan. URL-, kod- och printf-jämförelse godkänd efter kontroll av skiljetecken vid URL. Väntar på Weblate.

OSGeoLive: ytterligare fyra kontextgranskade strängar i GeoMoose, SAGA, QGIS Server och iD. Återställde svensk text i en tidigare engelskspråkig länkbeskrivning. msgfmt och l10n-lint godkände deltan (0 fel, en versalvarning för produktnamnet iD). Väntar på Weblate.

OSGeoLive: sammanställd uppladdningskö i pending-osgeolive/upload-queue, 88 komponentfiler med 302 ändrade poster mot sparat serverunderlag. Samtliga klarar msgfmt, l10n-lint 0 fel och 7 varningar. Kontrollerat källans URL:er, RST-roller, printf och XML-taggar. Två URL-avvikelser i kontrollen var skiljetecken. Efter kontroll rättades även PostGIS- och MapCache-snabbstart. Kön är ännu inte uppladdad. API svarar 403 med Cloudflare challenge.

OSGeoLive: utökad kontextgranskning av GeoExt, MapServer, QGIS, OTB, OSM, GDAL, JTS, Mapnik och OpenLayers. Uppdaterad kö sparad. msgfmt godkände samtliga översiktsdeltan, l10n-lint 0 fel. Stavningsavvikelser i kön omfattar främst produktnamn, kod och engelska gränssnittsetiketter.

MapCache overview: Weblate rapporterade 5 uppdaterade, 0 hoppade över, 0 saknade. Samtliga fem ändrade texter återlästa i söktabellen och jämförda med deltat. Fullständig PO-återläsning via nedladdningslänken svarade inte.

Weblate: samtliga deltaanslutningar för GDAL, GeoExt, GeoTools, Natural Earth, QGIS, QGIS Server, MapServer, JTS, Mapnik, OpenLayers, OSM dataset och OTB matchade återlästa käll- och måltexter i söktabellen. MapCache verifierades separat. Detta är textjämförelse av deltan, inte bytejämförelse av hela PO-filer. ETF-uppladdning fick anslutningsfel och är obekräftad. Övriga översikter och snabbstartsdeltan väntar fortfarande på uppladdning. API svarar HTTP 403. Fullständig manuell radgranskning återstår.

Lokal följdgranskning: GRASS wxGUI tre ytterligare rättningar av vektorobjekt (25 poster i kumulativt delta). PostGIS Manual fyra rättningar av spatial features och ett stavfel (22 poster i kumulativt delta). msgfmt godkände båda deltan, l10n-lint gav 0 fel och en varning i PostGIS. Uppdateringarna är ännu inte uppladdade. Fullfilskontroll och manuell radgranskning återstår. API med sparad OSGeo-token svarar fortsatt 403.

OSGeoLive: följdgranskning av snabbstart för GeoExt, GeoMoose, gvSIG, OpenLayers, pygeoapi, QField och Natural Earth rättade GIS-objekt. Ytterligare språkfel i internationalisering och SAGA rättades. Kön har 95 filer och 329 poster. msgfmt godkände samtliga, l10n-lint gav 0 fel och 10 varningar före sista två språkändringarna. Stavningsrapporten innehåller även kod, namn och engelska gränssnittsetiketter som behöver kontextbedömning. Webbläsaren återgår till ERR_FILE_NOT_FOUND vid uppladdning. ETF är obekräftad och kvar i kön. Ingen ny serveruppdatering bekräftad för dessa följdrättningar.

OSGeoLive index (4), contact (6), download (3), metrics (1): uppladdade och samtliga 14 käll- och måltexter jämförda i Weblates söktabell efter normalisering av blanksteg. Fullständig PO-filjämförelse återstår. Webbläsaren fungerade från en ny flik.

OSGeoLive ETF, GeoNetwork, GeoNode, GMT, GPSPrune, iD, JOSM och MapProxy overview: 37 poster behandlade, samtliga käll- och måltexter matchar Weblates söktabell efter blankstegsnormalisering. GeoNetwork och GMT hade vardera två redan likalydande poster.

OSGeoLive: översikter, snabbstarter och övriga 95 köfiler hanterade via Weblate. Samtliga 329 köposter textjämförda i sökvyn med normaliserade blanksteg, inklusive redan likalydande poster. PostGIS Manual: 22 uppdaterade, hela serverfilen hämtad och samtliga 22 aktiva käll-/kontextposter exakt matchade utan fuzzy. GRASS wxGUI: webbläsaren visar inloggningssidan i stället för importformuläret. GRASS-deltan återstår.

GRASS modules: 154 behandlade, 55 uppdaterade, 99 överhoppade; samtliga 154 matchar nedladdad PO exakt. GRASS wxGUI: 25 behandlade, 17 uppdaterade, 8 överhoppade. Samtliga 25 matchar aktiv sökvy efter blankstegsnormalisering, men nedladdad PO avviker fortfarande för 17. Fullfilsynkronisering är obekräftad.

### Teknisk och språklig följdgranskning
OSGeoLive: GeoExt, PostGIS, MapCache, Jupyter och virtualisering fick ytterligare 15 källmatchade rättningsposter i nio deltan. Importerna rapporterade totalt 10 uppdaterade och 5 överhoppade. Samtliga poster återlästes i sökvyn med blankstegsnormalisering. Kodvärdena Africa och Asia behölls eftersom Python jämför dem bokstavligt. RST-länk, XML, psql-kommandon och kodkommentarer återställdes. msgfmt och l10n-lint godkände deltan.
GRASS: 7 komponenter fick 21 språkposter i följddeltan. Weblate rapporterade 6 uppdateringar och 15 överhoppade. Nedladdade serverfiler för grasslibs, grassmods och deras 8.5/8.6-grenar samt grasswxpy matchade samtliga respektive följdposter exakt. GRASS wxGUI 8.5/8.6 har ännu inte kontrollerats för motsvarande Legend-rättning. Tidigare GRASS wxGUI-delta verifierades i sökvyn men avvikelse i nedladdad fil kvarstår för dess 17 poster.
GRASS-följddeltan klarade msgfmt och l10n-lint. Rättade bland annat ”Spännande...” för Exiting och ”Historia” för kartans Legend. Gradient används om färggradient i teckenförklaringen.
Även wxGUI 8.5 och 8.6 hade redan rätt ”Teckenförklaring”, bekräftat i nedladdade filer. Inga uppladdningar behövdes.

GRASS: fem ytterligare språkfel per modulgren och två per biblioteksgren korrigerades och exakt återlästes i huvudversionen och 8.5/8.6. I versionsgrenarna var dessa redan rättade. Två terminologirättningar i grasslibs och två i PostGIS Manual uppdaterades. GRASS 8.5/8.6 rapporterade redan likalydande vid import. Nedladdade filer matchade följddeltan. TBX-kontroll av katalogerna gav 1 613 kontextkandidater, inklusive böjningar, tekniska värden och andra betydelser. Dessa är inte automatiskt fel. GNOME/Fedora/KDE i swedish-tm användes som referens för 700 avvikande exakta träffar. Fullständiga kandidat- och stavningslistor finns i verification. Hunspell kontrollerade hela GRASS och PostGIS-manualen, med många tekniska namn, kod och markup som undantag. Fullständig manuell bedömning av kandidaterna återstår.

PostGIS Manual: fem språkförbättringar uppdaterade och exakt återlästa. Ytterligare tio poster skickades för geometriterminologi och teknisk svenska. Weblate uppdaterade åtta, två hittades inte eftersom de endast finns som utgångna poster i exporten. De åtta aktiva posterna matchar serverfilen. msgfmt och l10n-lint godkände deltan. Utgångna poster lämnades orörda.

PostGIS Manual: ytterligare 35 linjesträngstexter uppdaterades och återlästes exakt. Fem tidigare språkposter och tre idiomposter verifierades också. En idiompost var redan likalydande. XML-taggar i dessa deltan jämfördes och msgfmt/l10n-lint gav 0 fel.
PostGIS Manual: 35 linjesträngstexter och fyra texter om snäppning och omslutande rektanglar uppdaterade och exakt återlästa. XML-markup jämförd. Källans utgångna poster uteslöts.
PostGIS Manual: åtta ytterligare markup- och grammatikrättningar skickades och återlästes exakt. SQL-typnamn i varname bevarades.
GRASS wxGUI: sex felaktiga formuleringar om avlastning och databasfel rättades i huvudversionen. 8.5 och 8.6 rapporterade redan likalydande. Huvudversionens sex poster matchar nedladdad fil. Versionsgrenarnas tidigare nedladdningar innehöll ännu äldre värden och behöver återläsas på nytt.
wxGUI 8.5 och 8.6: de sex avlastnings- och databasrättningarna var redan likalydande i Weblate och har nu verifierats exakt i nedladdade filer.
GRASS kategorinummer: 3 + 22 + 1 rättningar i huvudkomponenterna, exakt återlästa. Motsvarande versionsdeltan kontrollerade lokalt inför import.
Samtliga 52 kategoriposter i GRASS 8.5/8.6 var redan likalydande vid import och matchade nedladdade filer exakt.
GRASS: 3 biblioteks- och 10 modulposter om X11, tolkning, tidsstämplar och omklassificering kontrollerades mot källkoden. Huvudversionen uppdaterade 11 och hade två redan likalydande. Versionerna 8.5/8.6 hade redan motsvarande texter. Samtliga följdposter återlästa exakt i serverfilerna.

OSGeoLive: nio serverfiler återlästa och samtliga 23 följdposter exakt jämförda, inklusive fem rättningar av innehållsbortfall. DigiAgriApp App: 13 språkposter uppdaterade och exakt återlästa; 444 poster behandlades vid ARB-importen. msgfmt/l10n-lint godkände PO-deltan och l10n-lint godkände ARB.

Stavningskandidater för följddeltan granskade: OGC, GeoJSON, GML, WFS, OpenAPI, GeoExt, ExtJS, OpenLayers, Itasca och pygeoapi är namn eller standarder. Sammansättningar med dessa är avsiktliga. airports och County Boundaries är gränssnittsetiketter, serverVersion och appVersion är variabler. URL- och RST-kontroll godkänd efter normalisering av avslutande interpunktion.

DigiAgriApp QGIS: 11 uppdaterade, 2 redan likalydande. Samtliga 13 poster exakt återlästa i serverfilen.

DigiAgriApp webbplats: 18 rättningar och presentation: 1 uppdaterad, 3 redan likalydande. Samtliga följdposter återlästa exakt. l10n-lint godkände ARB och TS, lrelease6 kompilerade 135 QGIS-poster. TS-formatjämförelse gav inga avvikelser.

GRASS: 7 huvudposter följdrättade, 6 uppdaterade och 1 likalydande. 14 versionsposter redan likalydande i 8.5/8.6. PostGIS: 12 uppdaterade. Samtliga följdposter återlästa exakt. msgfmt och l10n-lint godkände.

DigiAgriApp: ett formaterat procenttecken återställt och verifierat. OSGeoLive: MapCache RST-länk uppdaterad och verifierad. Sponsor-URL fanns redan korrekt i den länkade komponenten.

PostGIS: fyra tekniska språkförbättringar uppdaterade och exakt återlästa. GRASS och DigiAgriApp grammatik- och formatföljder verifierade enligt ovan.

OSGeoLive: fyra tekniska literalrättningar verifierade i serverfiler. PostGIS-snabbstart 15 språkposter verifierade efter trimning av slutblanksteg. Kommandosnabbstart 11 poster importerade; filnedladdningen misslyckades, men de ändrade måltexterna kontrollerades i Weblates sökvy.

OSGeoLive QGIS Quickstart: filimport gav HTTP 524. 19 avvikande måltexter sparades därför enskilt i redigeraren och återlästes. Två statusrader hade citerad YAML-form men måltexterna matchade vid kontroll. Källmatchade delta finns i osgeolive-qgis-quickstart-followup.po. Tidigare PostGIS-snabbstart och kommandosnabbstart är verifierade enligt ovan.

OSGeoLive startsidor: index, contact, download, metrics och prior_applications fick sammanlagt 37 källmatchade rättningar. osgeo_contact var redan likalydande. Filimport svarade opålitligt eller gav 524, så måltexterna sparades i redigeraren och återlästes efter sidladdning. 38 måltexter inklusive osgeo_contact verifierades. Deltan och hela lokala granskningsfiler finns i root-followup. msgfmt och l10n-lint gav 0 fel.

OSGeoLive presentation: 26 rättningar av språk, produktnamn och logotypidentifierare återlästa i redigeraren. Hela presentationskatalogens 284 poster genomgångna. Deltat klarade msgfmt och l10n-lint utan fel. Stavnings- och terminologikontroll behöver fortsatt kontextbedömning för andra komponenter.

OSGeoLive sponsors och sponsors_osgeo: 23 ändrade måltexter återlästa i redigeraren, inklusive återställda personnamn, kontouppgifter och tekniska identifierare. Källans contributors.csv och translators.csv användes för namnkontroll. Deltan klarade msgfmt och l10n-lint (0 fel, 4 varningar om bland annat identiska namn). Filimport gav 524, därför sparades rättningarna enskilt. Hela katalogerna finns i sponsors-followup.

OSGeoLive copyright: 13 måltexter korrigerade och återlästa i redigeraren. Licenshänvisningar och bildsubstitutioner bevarade. msgfmt och l10n-lint godkände delta och helfil.

OSGeoLive: åtta tekniska rättningar i GeoServer, GeoExt, MapServer, OpenLayers och pygeoapi återlästa i redigeraren. Datakällor, objekttabeller, RST-länkar och kodidentifierare korrigerade. msgfmt och l10n-lint godkände deltan och helfiler med 0 fel.

GRASS grassmods och 8.5/8.6: två renderingstermer per gren rättade och återlästa. Källkoden för m.nviz.image visar ljusemission på ytor. Deltan klarade msgfmt och l10n-lint. Versionsgrenarna överlappar huvudgrenen.

PostGIS Manual: 39 identifierarrättningar importerades, 12 markupjusteringar och 27 WKT-/kodrättningar samt en sista WKT-rättning rapporterades uppdaterade. Källans SQL- och WKT-värden jämfördes lokalt, och sökvyn verifierade exempelvis valid_detail, geometry_dump, feature_type och POINT. Full serverfiljämförelse för denna omgång återstår. Weblates sökning hastighetsbegränsade en omfattande sökning. msgfmt och l10n-lint godkände deltan. Granskningsfilen finns i postgis-identifiers.
PostGIS Manual: ytterligare 27 WKT-/kodrättningar, 1 korrigerat WKT-exempel och 8 tekniska identifierarrättningar rapporterades uppdaterade. Sökvy återläst för bland annat outdbfile, POINT, valid_detail och filnamn. De importerade filerna validerades med msgfmt och l10n-lint. Fullständig återläsning av denna senaste omgång saknas. Tekniska värden i XML har bevarats i deltan.

PostGIS Manual: parameter-followup (29), remaining-identifiers (10), technical-prose (8), parameter-tags (16), last-tags (7) och punctuation (1) importerades med samtliga poster uppdaterade och inga saknade. Rättade bland annat SQL-parametrar, tekniska namn, kodtaggar och interpunktion. msgfmt och l10n-lint kördes på deltan och respektive helfil. Hunspell och TBX-kandidater sparades för de fem första deltan. Representativa poster återlästes i sökvyn, inklusive aface, param_pctconvex och XYZM. Fullständig återläsning av samtliga nya poster återstår.

PostGIS Manual: punctuation (1), final-markup (3), install-prose (10) och code-integrity (41) importerades med samtliga uppdaterade. Sökvy återläst för interpunktion och installationsanvisningar samt tidigare 29+10+8+16+7 deltan genom importkvitton och delvis sökvy. msgfmt och l10n-lint körda på helfil/delta för markup och kod. Fullständig serverfiljämförelse återstår. Weblate-nedladdningslänken gav ingen lokal fil vid försök.
PostGIS Manual: code-reconcile (5) importerades, 5 uppdaterade. Tidigare final-markup (3), install-prose (10) och code-integrity (41) importerades också med fullständiga kvitton. Ytterligare återläsning av hela deltaomgången pågår. SQL-kod har jämförts mot källtext.
PostGIS Manual: code-reconcile 5, database-prose 9 uppdaterade med importkvitton. Sista fuzzy-posten sparades utan flagga i redigeraren efter att XML-kontrollen krävde borttagning av två onödiga varname-taggar. Komplett serverexport 13 jämförd mot lokal fil för samtliga 6 123 aktiva poster. En tidigare lokal POINT-exempeltext avvek från korrekt servervärde och den lokala filen synkroniserades. Inga fuzzy-poster i exporten. msgfmt och l10n-lint körda på exporten. Senaste delta har sammanlagt 133 unika källposter.
GRASS grasslibs och grassmods: ytterligare 22 respektive 23 språkposter granskade, samt 3 respektive 17 kontexträttningar. Huvudversionerna importerade 22 och 22 uppdateringar i första omgången (en modulpost redan likalydande), därefter 3 och 17. Versionsimporter 8.5/8.6 rapporterade likalydande för kontexträttningar. För språkposterna matchar samtliga 22/23 i respektive komplett serverexport för huvudversionen och 8.5/8.6. Sökvy kontrollerad för exempel i 8.6. Kontexträttningarna är kvitterade, fullfilsexport efter dem väntar till nästa dygn. msgfmt och l10n-lint körda på huvudfiler och deltan.
GRASS: ytterligare 2 grasslibs- och 8 grassmods-fraser rättade. Huvudversionerna uppdaterades med 2 respektive 8 poster. Sökvy för grassmods 8.6 bekräftade exempel. Versionsimporter av föregående kontextdelta rapporterade likalydande, vilket stämmer med länkade arkiv. Fullfilskontroll efter senaste rättningarna väntar till nästa dygn enligt hämtningsregeln.
OSGeoLive: fem språkposter för deegree, pygeoapi, ETF, virtualisering och 52nSOS importerade komponentvis. Första samlade importen hittade inte fyra poster och följdes av separata lyckade importer. deegree återläst i sökvyn. msgfmt och l10n-lint gav 0 fel. Fullständig återläsning av de övriga fyra återstår.
OSGeoLive: samtliga fem nya poster återlästa i sökvyn och matchade granskade måltexter.
GRASS: sista 1 grasslibs- och 3 grassmods-poster importerade; grassmods-tidsintervallet återläst. PostGIS: ytterligare 3 språkfel importerade, ett återläst i sökvyn. Fullfilskontroll efter dessa senaste ändringar återstår enligt dygnsregeln. OSGeoLive lokal export omfattar 129 PO-filer och 7 013 aktiva poster utan tomma eller fuzzy-poster. Äldre lokala exporttexter kan föregå de senaste fem verifierade rättningarna.

OpenLayers snabbstart: två rättningar av händelsehantering importerade och återlästa i sökvyn. GRASS wxGUI: elva språk- och terminologirättningar importerade. Versionskontroll av 8.5/8.6 visade att de flesta redan var uppdaterade genom länkningen. Den flerradiga posten rättades direkt i båda versionerna och återlästes i 8.6. msgfmt godkände helfil och delta, l10n-lint gav 0 fel.
PostGIS Manual: 23 parameternamn och kodreferenser, 8 geometribeskrivningar, 5 booleska literalvärden och 6 innehållsrättningar importerade. Alla importkvitton rapporterade full uppdatering. Identifieraromgången och innehållsrättningarna återlästa i sökvyn, geometriposterna kontrollerade med några sökningar. msgfmt godkände helfiler/deltan och l10n-lint gav 0 fel. XML-kontroll av giltiga källfragment mot målfragment godkändes.
GRASS wxGUI: ytterligare två rättningar av splineinterpolering och filnamnstext importerade och återlästa i sökvyn. msgfmt och l10n-lint godkände. Fullständiga versionsfiler kan hämtas nästa dygn enligt hämtningsregeln.
OSGeoLive GDAL och MapServer: 8 respektive 14 språkändringar. Weblate rapporterade 8 och 13 uppdaterade, en MapServer-post redan likalydande. Sökvyn återgav de nya formuleringarna, inklusive det fullständiga MapServer-exemplet. msgfmt och l10n-lint körda på helfiler och deltan.
OSGeoLive: XyGrib snabbstart 6, pygeoapi snabbstart 7 samt pygeoapi följdimport 2 uppdateringar verifierade i sökvyn. Två längre pygeoapi-avsnitt kompletterades med källinnehåll som saknades. msgfmt och l10n-lint godkände.
OSGeoLive OpenLayers översikt: 8 måltexter granskade, 7 uppdaterade och 1 likalydande. Samtliga återfunna i sökvyn. För GDAL, MapServer, XyGrib och pygeoapi har ytterligare källmatchade rättningar skickats och kontrollerats enligt ovan.
OSGeoLive JTS och GeoExt: vardera 7 granskade ändringar, 6 uppdaterade och 1 likalydande per komponent. Samtliga måltexter återfunna i sökvyn. msgfmt och l10n-lint godkände.
OSGeoLive GeoMoose översikt: 8 granskade måltexter, 7 uppdaterade och 1 likalydande. Samtliga återfunna i sökvyn. msgfmt och l10n-lint godkände helfil och delta.
OSGeoLive: tre feltolkningar av client/community korrigerade i 52nSOS, QField och OpenJUMP. Samtliga tre uppdateringar återlästa i sökvyn. msgfmt och l10n-lint godkände. Komponentstatistik sparad i osgeolive-component-status.json avser tidigare serverögonblicksbild, inte en ny fullfilshämtning.
GeoNode översikt: 7 ytterligare ändrade måltexter, återfunna i Weblates sökvy. Importkvittot kunde inte läsas på grund av timeout; sökresultaten bekräftar måltexterna. msgfmt och l10n-lint gav 0 fel.
GeoNode översikt och snabbstart, GeoNetwork översikt samt GeoStyler översikt och snabbstart: 9, 12, 9, 8 respektive 15 måltexter granskade. GeoNetwork-importen rättades efter upptäckt av en för bred namnmatchning. Sökvy bekräftade måltexterna. msgfmt och l10n-lint körda på helfiler/deltan. GeoNode och GeoStyler använder tidigare serverögonblicksbilder med överlagrade tidigare rättningar.
EOxServer snabbstart och GeoNetwork snabbstart: 16 respektive 15 ändrade måltexter, importkvittot anger 14 respektive 13 uppdaterade och 2 likalydande per fil. Centrala poster återlästa i sökvyn. msgfmt och l10n-lint godkände helfiler/deltan.
EOxServer översikt: 8 måltexter granskade, 6 uppdaterade och 2 likalydande, samtliga återfunna i sökvyn. msgfmt och l10n-lint körda på helfil och delta.
GeoServer översikt: 8 måltexter, 7 uppdaterade och 1 likalydande. Återlästa i sökvyn, inklusive fullständig kartbildsbeskrivning. msgfmt och l10n-lint godkände.
OSGeoLive översikter: GeoTools, GEOS, GMT, GRASS, INSPIRE, Mapnik, OGC, Open Data Cube, PyWPS, SpatiaLite och t-rex har fått kontextuella rättningar. Weblate kvitterade importer utan saknade poster. Representativa måltexter återlästa i sökvyn. INSPIRE:s två semikolon korrigerades även direkt i redigeraren och kontrollerades. Helfiler och deltan finns i respektive *-overview-katalog. msgfmt och l10n-lint körda. validation.json och spelling-candidates.txt innehåller tekniska jämförelser, TBX-kandidater och stavningskandidater. Kandidater är inte automatiskt godkända.
OSGeoLive: ytterligare översikter för Natural Earth, North Carolina, NetCDF, OSM-data, OSM, PROJ, OpenCPN, OTB, QField, QGIS Server, Re3gistry, SAGA och ZOO-Project importerade med kvitton utan saknade poster. Representativa måltexter återlästa i sökvyn. OSM-filnamn och QGIS-parameter SELECTION återställda. msgfmt, l10n-lint, teknisk tokenjämförelse, TBX och hunspell körda. Fullständig serverjämförelse väntar enligt dygnsregeln.
OSGeoLive: gvSIG, iD editor, istSOS, JOSM, JTS och Jupyter översikter granskade (64, 24, 29, 38, 32, 30 poster). Importerade 18, 3, 7, 10, 5 och 8 ändringar. Weblate uppdaterade 14, 2, 4, 7, 2 och 6, övriga likalydande, inga saknade. Exempel återlästa i sökvyn. msgfmt, l10n-lint, hunspell och TBX körda, tekniska tokenjämförelser utan avvikelser.
OSGeoLive: gpsprune, leaflet, mapbender, mapcache, mapproxy, marble, pgrouting, pycsw och rasdaman översikter granskade. 5, 5, 6, 6, 7, 6, 5, 4 och 4 ändrade poster importerade. Inga saknade; exempel för varje komponent återlästa i sökvyn. msgfmt, l10n-lint, hunspell, TBX och teknisk tokenjämförelse körda.
OSGeoLive: gdal, geoext, geomoose, openjump, openlayers, postgis, pygeoapi, qgis och xygrib översikter granskade. 3, 3, 1, 1, 1, 3, 1, 2 och 1 ändrade måltexter importerade. Sökvy bekräftade exempel för alla nio. msgfmt, l10n-lint, hunspell, TBX och tokenjämförelse körda.
