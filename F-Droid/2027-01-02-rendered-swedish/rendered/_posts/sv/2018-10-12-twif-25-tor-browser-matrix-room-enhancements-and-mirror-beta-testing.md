---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 25
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:matrix.org](https://matrix.to/#/#fdroid:matrix.org)'
number_of_updated_apps: 114
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 25 – Tor Browser, förbättrat Matrix-rum och betatest av speglar'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret finns Tor Browser hos Guardian Project, ett förbättrat Matrix-rum, en bättre nedre stapel i F-Droid och en betaspegel för testning. Dessutom kommer 11 nya appar och rekordmånga **{{ page.number_of_updated_apps }}** uppdateringar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Tor Browser tillgänglig i Guardian Projects förråd

En alfaversion av nya Tor Browser finns nu i Guardian Projects förråd. Det
är samma APK-fil som på Tor Projects webbplats. Guardian Project arbetar med
att få ett [reproducerbart](https://reproducible-builds.org) bygge, och när
det är klart ska vi arbeta för att lägga till den reproducerbart byggda
versionen av Tor Browser i F-Droid.

Under tiden söker vi en volontär som vill lägga till en version som inte
byggs reproducerbart i F-Droid. Det vore bra om någon med erfarenhet av att
bygga Fennec kunde försöka bygga Tor Browser.

#### Vi utökar vår närvaro på Matrix

Vi har haft en IRC-kanal på Freenode sedan åtminstone 2014, och den har
varit länkad till Matrix sedan Matrix började länka Freenode. Under det
senaste året har vi anpassat Matrix-delen av rummet och bland annat lagt
till en fin rumsbild, men möjligheterna att anpassa det på det sättet är
begränsade.

Därför skapade vi den här veckan ett Matrix-rum och länkade det manuellt
till IRC. Det innebär att vi nu har ett Matrix-rum som vi själva styr
helt. Vi har kunnat göra historiken offentlig, så alla kan läsa de gamla
loggarna på
[https://view.matrix.org/alias/#fdroid:matrix.org](https://view.matrix.org/alias/%23fdroid:matrix.org).
Vi har också listat rummet i rumsförteckningen på matrix.org, så att den som
söker efter F-Droid faktiskt kan hitta oss.

Till sist går det nu att nå rummet på
[#fdroid:matrix.org](https://matrix.to/#/#fdroid:matrix.org). Aliaset
tillhörde tidigare ett fristående F-Droid-rum som funnits på Matrix sedan
januari 2017. De har vänligt nog låtit oss använda aliaset för vårt rum,
vilket vi uppriktigt tackar för.

#### Kompakt nedersta navigeringsrad i F-Droid-klienten

**[@Licaon_Kter](https://forum.f-droid.org/u/Licaon_Kter)** arbetar med en ändrad nedersta navigeringsrad i F-Droid-klienten som ger mer plats för text genom att fälla ihop inaktiva objekt. Det bör rätta problemen med avklippt text på andra språk än engelska. Du kan se det i funktion [här](https://gitlab.com/fdroid/fdroidclient/merge_requests/756).

#### Tutanota på F-Droid uppmärksammas i Linux Journal

Tutanota och berättelsen om hur de anpassade sin app för F-Droid har
[uppmärksammats](https://www.linuxjournal.com/content/foss-project-spotlight-tutanota-first-encrypted-email-service-app-f-droid)
i Linux Journal. Om du har [följt vår blogg]({% post_url
2018-09-03-replacing-gcm-in-tutanota %}) låter det förstås bekant.

#### Betaspegel redo för testning

Tetaneutral är en ideell internetleverantör i Toulouse i Frankrike. De har
erbjudit sig att vara värd för en spegel av vårt huvudsakliga F-Droid-förråd
och arkivet. Vi betatestar konfigurationen nu. Om du vill prova den kan du
[trycka
här](https://fdroid.tetaneutral.net/fdroid/repo?fingerprint=43238D512C1E5EB2D6569F4A3AFBF5523418B82E0A3ED1552770ABB9A9C9CCAB)
på din mobila enhet för att lägga till den som en ”användarspegel” för
f-droid.org. Länken fungerar inte på en dator eller om F-Droid-appen inte är
installerad.

#### Nya appar

* **[Cool Mic](https://f-droid.org/packages/cc.echonet.coolmicapp/)** är en
  källklient för Icecast med öppen källkod. Den direktströmmar ljud från
  Android-enhetens mikrofon eller mikrofon-/linjeingång till valfri
  Icecast-server.

* Har du velat skapa en fiktiv värld för din nästa roman, serie, ditt
  filmmanus eller något annat, men haft svårt att hålla ordning på allt?
  **[World Scribe](https://f-droid.org/packages/com.averi.worldscribe/)**
  underlättar skapandet genom att låta dig hålla reda på alla viktiga delar
  av världen, inklusive hur de hänger samman.

* **[Cryptolitycs](https://f-droid.org/packages/com.fproject.cryptolitycs/)**
  ger snabb och enkel tillgång till information om kryptovalutor och låter
  dig följa kryptovalutamarknaden.

* **[Identify Dog
  Breeds](https://f-droid.org/packages/com.jstappdev.dbclf/)**: Identifiera
  över hundra olika hundraser med din smarttelefon.

* **[CPU Info](https://f-droid.org/packages/com.kgurgul.cpuinfo/)**:
  Information om enhetens hårdvara och programvara.

* **[XOverrideHeadphoneJackDetection](https://f-droid.org/packages/de.antonarnold.android.xoverrideheadphonejackdetection/)**
  är en Xposed-modul som låter dig manuellt åsidosätta Android-enhetens
  identifiering av hörlursuttaget.

* **[Calcvac](https://f-droid.org/packages/de.drhoffmannsoftware.calcvac/)**:
  Beräkna endimensionella tryckprofiler längs vakuumrör.

* **[SQRL - Main](https://f-droid.org/packages/org.ea.sqrl/)**: En
  implementation av SQRL (Secure Quick Reliable Login).

* **[Flyve MDM Agent](https://f-droid.org/packages/org.flyve.mdm.agent/)**:
  Hantera och säkra dina mobila enheter och appar effektivt.

* **[Quickly quit](https://f-droid.org/packages/quickly.quit/)**: Avsluta
  snabbt det du höll på med.

* {{ page.featured }}
  **[Manyverse](https://f-droid.org/packages/se.manyver/)**: Äntligen har en
  mobil klient för protokollet _[Secure
  Scuttlebutt](https://ssbc.github.io/secure-scuttlebutt/)_ kommit till
  F-Droid! SSB är ett direktkommunikationsprotokoll och socialt nätverk
  optimerat för användning offline och utan fast infrastruktur. Du kan dela
  meddelanden lokalt via Bluetooth eller Wi-Fi, direkt med vänner över
  internet eller vid behov använda mer centraliserade noder som kallas
  ”pubs”.

    För mer ingående information om utvecklaren André Staltz och hans motivation kan du se TEDxGeneva-föredraget [It's time to build our own Internet](https://www.youtube.com/watch?v=UjfWAbGfPh0) och det nyare [Reinvent the social web](https://www.youtube.com/watch?v=8GE5C9-RUpg). Läser du hellre kan du se hans uppmärksammade blogginlägg [The Web began dying in 2014, here's how](https://staltz.com/the-web-began-dying-in-2014-heres-how.html) och uppföljaren [A plan to rescue the Web from the Internet](https://staltz.com/a-plan-to-rescue-the-web-from-the-internet.html).

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.major }} Många ändringar har gjorts i **[VPN
  Hotspot](https://f-droid.org/packages/be.mygod.vpnhotspot/)**, vars
  uppdateringar vi inte har tagit med sedan början av juni. Vid
  uppdateringen direkt från 1.3.2 till 2.0.3 har reglerna för maskering
  förbättrats. Appen har också fått autostart, mörkt tema och stöd för
  Android TV. Appen kan identifiera och blockera oönskade klienter och
  registrera bandbredd per klient. Dessutom finns många
  gränssnittsförbättringar och rättningar. Observera att funktionaliteten är
  begränsad utan rootåtkomst.

* **[PasteBin](https://f-droid.org/packages/com.anoopknr.pastebin/)** är en
  klient för Ubuntu pastebin. Den uppdaterades från 1.0 till 1.5 med ett
  stabilt och responsivt gränssnitt, nya alternativ för att visa senaste
  inlägg och information om appen, nya anpassade verktygs- och menyrader
  samt vanliga felrättningar.

* **[DuckDuckGo Privacy
  Browser](https://f-droid.org/packages/com.duckduckgo.mobile.android/)**
  uppdaterades från 5.10.3 till 5.10.4 med optimeringar av funktionen som
  uppgraderar anslutningar till HTTPS.

*   **[TrebleShot](https://f-droid.org/packages/com.genonbeta.TrebleShot/)**
    låter dig skicka och ta emot filer via tillgängliga anslutningar och
    pausa och återuppta överföringen även om ett fel
    inträffar. Uppdateringen från 1.2.7.2 till 1.2.7.5 ger bättre stöd för
    Android 9 (Pie), uppdaterat tema och mörkt tema samt ett förbättrat
    utseende för appen och QR-läsaren. Nya och uppdaterade översättningar
    och felrättningar ingår också.

* **[PocketMaps](https://f-droid.org/packages/com.junjunguo.pocketmaps/)**
  är en kartvisare med navigering och stöd för
  offlineanvändning. Uppdateringen från 2.0 till 2.3 låter dig läsa in
  GPX-filer för att visa analys och rutt, automatiskt stänga av
  röstvägledningen under telefonsamtal och visa hämtningar i
  aviseringsfältet. Appen accepterar nu geo:-länkar från andra appar och har
  flera gränssnittsförbättringar.

*   **[Calculator](https://f-droid.org/packages/com.simplemobiletools.calculator/)**
    4.2.0 har några uppdaterade bibliotek och översättningar.

* **[File
  Manager](https://f-droid.org/packages/com.simplemobiletools.filemanager/)**
  4.3.1 har några felrättningar och förbättrade översättningar.

* **[Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/)**
  4.6.5 ger stöd för skärmutskärningar i Android 9 (Pie), snabbare sökning i
  video genom att dra fingret på sökreglaget längst ned, ett annat sätt att
  visa GIF-filer i helskärm och ett nytt reglage för bästa möjliga
  bildkvalitet. Flyttade objekt behåller sin favoritmarkering. Många mindre
  förbättringar och rättningar ingår också.

* **[Elementary](https://f-droid.org/packages/com.ultramegatech.ey/)** är en
  enkel referensapp för periodiska systemet och grundämnena. Version 0.9.0
  kräver nu minst Android 4.0, tidigare 2.3, och har uppdaterade videor för
  argon, tenn och dubnium.

* {{ page.major }}
  **[Qz](https://f-droid.org/packages/com.vonglasow.michael.qz/)** (uttalas
  ”queues”) ansluter till en RDS/TMC-mottagare för att få aktuella
  trafikmeddelanden som hjälper dig att undvika köer. Version 2.0.0 kan
  skicka nya meddelanden som TraFF-flöden till appar som stöder dem,
  uppdaterar platstabeller och rättar ett fel som gjorde att
  meddelandelistan missade vissa uppdateringar.

* {{ page.major }}
  **[Wownerujo](https://f-droid.org/packages/com.wownero.wownerujo/)**
  bygger på Wownero, en modifierad avgrening av kryptovalutan Monero. Efter
  uppdateringen från 1.6.4.0 till 2.3.0.1 bygger appen på Wownero v0.3.0.0
  Cool Cage.

* **[Tricky
  Tripper](https://f-droid.org/packages/de.koelle.christian.trickytripper/)**
  är ett verktyg för att hantera resekostnader även offline. Version 1.6.0
  rättar hämtning av valutauppgifter från nätet, men utan stöd för El
  Salvadors colón och Sambias kwacha.

* **[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/)** 3.37.2
  innehåller uppdaterade användarvillkor.

* **[EtchDroid](https://f-droid.org/packages/eu.depau.etchdroid/)** hjälper
  dig att skriva avbildningar till USB-enheter. Du kan skapa ett startbart
  GNU/Linux-USB-minne när den bärbara datorn är trasig och du befinner dig
  mitt i ingenstans. Rootbehörighet krävs inte. Version 1.3 ger ett mörkt
  tema, möjlighet att öppna avbildningar från en filhanterare och en
  tillfällig lösning på ett problem i Android 9 (Pie).

* **[NetGuard](https://f-droid.org/packages/eu.faircode.netguard/)**
  uppdaterades från 2.207 till 2.212 och kontrollerar nu om en alltid aktiv
  VPN-anslutning används. Uppdaterade översättningar och några rättningar
  ingår.

* **[Tachiyomi](https://f-droid.org/packages/eu.kanade.tachiyomi/)** är en
  mangaläsare. Version 0.8.0 innehåller många ändringar, bland annat en ny
  läsare med många rättningar, stöd för GIF, visning av alla
  biblioteksposter även om deras tillägg inte är installerade och flera
  andra felrättningar.

* **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  är en snabbmeddelandeapp med stöd för gruppchatt baserad på XMPP. Från
  version 2.3.0+fcr stöds TLS 1.3. Ljudspelaren kan nu släcka skärmen och
  växla till öronhögtalaren. Förgrundstjänsten aktiveras som standard på
  Android 8 (Oreo). Du kan visa mediefiler per kontakt i kontakt- och
  konferensinformationen och förhandsgranska och bekräfta dem innan du
  skickar dem. Färger genereras konsekvent, Tysta timmar har rättats på
  Android 8 och senare och ett val för videokvalitet har lagts till.

* {{ page.featured }}
  **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)** är
  en funktionsrik klient för flera
  [Mastodon](https://joinmastodon.org)-konton. Uppdateringen från 1.13.6
  till 1.15.2 innehåller många nyheter, nu med stöd för video och PeerTube:
  * Håll ned bokmärkesknappen för att bokmärka inlägg med ett annat konto
  * Verifierad webbadress på profiler (för närvarande bara på
    mastodon.social)
  * Stöd för att blockera hela instanser
  * Möjlighet att dela videor
  * Instruktionsvideor i menyn
  * Hantera PeerTube-videor (helskärm och kommentarer)
  * Användarnamnet visas inte i icke-kompakt läge
  * Filterproblem i det lokala flödet
  * Följ PeerTube-instanser med möjlighet att kommentera videor med
    Mastodon-konton
  * Direktmeddelanden i en kolumn (kan döljas i inställningarna)
  * Många andra ändringar, förbättringar och felrättningar

* **[Markor](https://f-droid.org/packages/net.gsantner.markor/)** 1.3.0 har
  släppts med temat ”Auto”, som automatiskt växlar mellan mörkt och ljust
  tema beroende på tid på dagen. Det stöder också Chrome Custom Tabs, börjar
  nu redigera dokument vid den senast kända markörpositionen och kan markera
  länkar i ren text. Ett långt tryck på en bild lägger nu till img-src med
  max-height, ett långt tryck på ”Special key” tar dig till början eller
  slutet av dokumentet och ett långt tryck på ”Open external” öppnar
  kontextsökningen. Dessutom har TextActions och Representation förbättrats
  och fel rättats.

* **[OsmAnd~](https://f-droid.org/packages/net.osmand.plus/)** 3.2.2 rättar
  en krasch vid start med kartor som inte använder latinska tecken,
  förbättrar renderingshastigheten på Android 8.0-enheter, ger stöd för
  redigering av polygonobjekt som inte är intressepunkter och lägger till
  knappen ”Mät” under Åtgärder i snabbmenyn för insticksmodulen för
  avståndsmätning.

* **[Open
  Camera](https://f-droid.org/packages/net.sourceforge.opencamera/)** 1.44.1
  ger många nya möjligheter:
  * Nytt fotoläge ”NR” för brusreducering, som tar en bildserie och riktar
    in och sammanfogar bilderna för att minska brus (endast Camera2 API,
    stöds bara på avancerade enheter)
  * Nytt fotoläge ”Focus {}” för fokusserier (endast Camera2 API)
  * Nytt alternativ under Inställningar/”Spökbild” för att lägga den senast
    tagna bilden eller en vald bild ovanpå bilden
  * Nytt alternativ under Inställningar/Skärmgränssnitt/”Visa
    ljudnivåmätare” för att visa ljudnivån på skärmen vid videoinspelning
  * Nytt alternativ under Inställningar/Videoinställningar/”Platt
    videoprofil (log)” för att spela in med en platt profil (endast Camera2
    API)
  * Nya alternativ under Inställningar/”Bearbetningsinställningar…” för
    kantläge och brusreduceringsläge (endast Camera2 API)
  * Nytt alternativ under Inställningar/Fotoinställningar/”Avståndsenhet”
    för att använda fot i stället för meter för GPS-höjd i bildstämpeln och
    videoundertexterna
  * När den främre kameran använder skärmblixt kan en ikon på skärmen nu
    visa om blixten kommer att utlösas
  * Nytt felsökningsalternativ för Camera2 API under
    Inställningar/”Fotoinställningar” för att inaktivera fotografering under
    videoinspelning (om enheten har problem med videoinspelning när Camera2
    API är aktiverat kan du prova att stänga av funktionen)
  * Camera2-stöd för höga fotoupplösningar (krävs för de högsta
    upplösningarna på vissa enheter, exempelvis Nokia 6 och Samsung Galaxy
    S6)
  * Vid start från ett intent känner appen nu igen en begäran om främre
    eller bakre kameran
  * Alternativ för videobithastighet på 150 och 200 Mbit/s (fungerar kanske
    inte på alla enheter)
  * Nya alternativ för ljudkälla vid video: UNPROCESSED (kräver Android 7)
    och `VOICE_RECOGNITION`
  * Delvis grekisk översättning (tack till Wasilis Mandratzis-Walz)
  * Nytt alternativ för att aldrig visa dialogrutan ”Nyheter” (under
    Inställningar/Skärmgränssnitt/”Visa nyhetsdialogrutan”)
  * _Många_ andra uppdateringar och felrättningar

* {{ page.major }} Vi verkar inte ha kunnat uppdatera **[PDF
  Converter](https://f-droid.org/packages/swati4star.createpdf/)** på två
  år. Nu har vi 8.3.3 i förrådet (tidigare 1.0), med för många ändringar för
  att lista. Vi har också tagit med några äldre versioner, och 2.5 är den
  senaste som kan installeras på Android 4.4. Alla senare versioner kräver
  minst Android 5.0.

#### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till {{
page.mastodonAccount }} och kom ihåg att tagga med {{ page.twifTag }}. Du
kan också använda {{ page.twifThread }} på forumet. Sista tid för nästa TWIF
är **torsdag** kl. 12.00 UTC.

Allmänna synpunkter kan också skickas via Mastodon. Vill du prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via {{ page.matrixRoom }} eller på [Telegram]({{ page.telegramRoom }}). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet]({{ page.forum }})**.
