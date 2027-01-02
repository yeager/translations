---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 23
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
number_of_updated_apps: 66
title: 'TWIF 23 – uppgraderingen till Stretch lyckades'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret har byggservern uppgraderats till Stretch,
SET-antifunktionen har rättats, nya F-Droid-tröjor är på väg och F-Droid 1.4
har markerats som stabil. Det finns 3 nya appar och {{
page.number_of_updated_apps }} uppdateringar, däribland Music Player GO,
FOSS Browser, StreetComplete och Bimba.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Uppgraderingen till Stretch lyckades

Byggserverns gästsystem har uppgraderats till Debian Stretch och har
publicerat sin första indexuppdatering!

#### SET-antifunktionen rättad

I den senaste indexuppdateringen har
[SET-antifunktionen](https://f-droid.org/wiki/page/Antifeature:SET) tagits
bort från alla appar. Om du undrar vad SET är så finns den faktiskt inte!
Det var felet. [Se
ärendet](https://gitlab.com/fdroid/fdroidserver/issues/565).

#### Nya F-Droid-tröjor på väg

<span style="font-variant: small-caps; text-transform: lowercase;">Hellotux</span>, som du kanske minns från [TWIF 15]({% post_url 2018-08-03-twif-15-announcing-f-droid-1-3 %}), lanserar nya [F-Droid-sweatshirts](https://www.hellotux.com/f-droid) på nätet. De bör snart finnas tillgängliga utöver de T-tröjor och pikétröjor som redan säljs. Kom ihåg att F-Droid får 3 € för varje såld tröja!

#### Nya appar

* **[MatLog
  Libre](https://f-droid.org/packages/com.pluscubed.matloglibre/)**:
  Logcat-läsare i Material Design-stil baserad på CatLog
* **[BatteryFu](https://f-droid.org/packages/com.tobykurien.batteryfu/)**:
  Spara batteri
* **[EtchDroid](https://f-droid.org/packages/eu.depau.etchdroid/)**: App som
  hjälper dig att skriva avbildningar till USB-enheter utan rootbehörighet

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[ICSdroid](https://f-droid.org/packages/at.bitfire.icsdroid/)** hämtar
  iCalendar-filer från nätet, till exempel skolans eller universitetets
  scheman eller ditt favoritlags matcher, och synkroniserar dem till lokala
  skrivskyddade Android-kalendrar. Inga andra data överförs och det finns
  inga konton eller inloggningar. Uppdateringen till 1.6 ger bättre stöd för
  stora kalendrar och flera mindre förbättringar.

* {{ page.major }} **[Music Player
  GO](https://f-droid.org/packages/com.iven.musicplayergo/)** fick en stor
  uppdatering till 3.0.0 och sedan ytterligare uppdateringar till 3.1.1. Det
  är oklart vilka
  [ändringar](https://github.com/enricocid/Music-Player-GO/releases) som
  gjorts.

* **[Nextcloud](https://f-droid.org/packages/com.nextcloud.client/)** 3.3.0
  ger stöd för papperskorgen, enhetens inloggningsuppgifter och
  medieströmning. Den har också ny medieidentifiering för AutoUpload,
  förbättrat stöd för skärmläsaren TalkBack, information om offline- och
  underhållsläge samt många fler förbättringar och felrättningar.

* **[Waistline](https://f-droid.org/packages/com.waist.line/)**,
  kaloriräknaren och viktloggen, uppdaterades från 2.2.3 till 2.3.3. Nu kan
  du ange egna inloggningsuppgifter för [Open Food
  Facts](https://world.openfoodfacts.org), ändra appens startsida samt
  aktivera stöd för fiberinnehåll och sätta mål för mättat fett och
  fibrer. Interna ändringar förbättrar prestandan och underlättar
  underhållet, och flera datumproblem har rättats.

* {{ page.major }} **[FOSS
  Browser](https://f-droid.org/packages/de.baumann.browser/)** släppte
  version 6.0. FOSS Browser är en enkel webbläsare baserad på Androids
  inbyggda WebView. Versionen har nya översättningar till traditionell
  kinesiska för Taiwan, italienska och portugisiska, och den polska
  översättningen har uppdaterats. Därutöver finns många fler rättningar och
  förbättringar.

* **[RasPi
  Check](https://f-droid.org/packages/de.eidottermihi.raspicheck/)**
  uppdaterades från 1.8.0 till 1.8.11 efter två år utan uppdateringar i
  F-Droid. RasPi Check visar aktuell systemstatus för en Raspberry Pi-dator
  i drift. Lägsta Android-version är nu 5.0, tidigare 2.3. Eftersom
  uppdateringen omfattar två år är ändringarna många och svåra att
  sammanfatta. Se
  [ändringsloggen](https://github.com/eidottermihi/rpicheck/releases) för
  detaljer.

* {{ page.featured }} {{ page.major }}
  **[StreetComplete](https://f-droid.org/packages/de.westnordost.streetcomplete/)**
  fick en stor uppdatering till 8.0! Formulären för uppdrag och
  dialogrutorna har gjorts om rejält för att bättre följa Googles ”Material
  Design 2.0”. Hämtningen av uppdrag har blivit smidigare och gör
  redigeringen enklare. Andra förbättringar omfattar ett nytt uppdrag om
  ”Järnvägskorsning” och förbättringar av flera befintliga
  uppdrag. Prestandaproblem vid hämtning av uppdrag, särskilt husnummer och
  byggnadstyper, har åtgärdats. Dessutom finns flera andra förbättringar av
  användarupplevelsen och vanliga felrättningar.

* **[FairEmail](https://f-droid.org/packages/eu.faircode.email/)** har haft
  många små utgåvor med en mängd ändringar. Vi har nu 0.69 i förrådet och
  fler är på väg. Se
  [ändringsloggen](https://github.com/M66B/open-source-email/releases?after=0.70)
  för detaljer.

* {{ page.major }}
  **[Bimba](https://f-droid.org/packages/ml.adamsprogs.bimba/)** lämnar
  betastadiet med version 2.0. Bimba är den första fria kollektivtrafikappen
  för resor i Poznań. Nytt i version 2.0:
  - officiell tidtabell från ZTM
  - VM kan användas utan tidtabell i offlineläge
  - tidtabellen i offlineläge använder exakta datum
  - VM är snabbare och mer tillförlitlig
  - favoritfunktionen har skrivits om från grunden
  - appen kan flyttas till extern lagring
  - nya färger, grått och grönt, som passar Poznańs nya stil
  - flera felrättningar

* **[Shelter](https://f-droid.org/packages/net.typeblog.shelter/)** kör
  appar som kan övervaka användaren i en isolerad profil. Version 1.2
  innehåller optimeringar och rättningar av initieringen, så fler enheter
  bör kunna använda Shelter. Delning inifrån appar får nu ske mellan
  profilerna, säkerheten vid interaktion mellan profilerna har förbättrats
  och den nya funktionen ”File Shuttle” har lagts till.

* {{ page.fdroid }}
  **[F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/)** 1.4
  släpptes för ungefär två veckor sedan men har nu markerats som aktuell
  stabil version. Den visas därför i uppgraderingslistan eller uppgraderas
  helt automatiskt om du har installerat [Privileged
  Extension](https://gitlab.com/fdroid/privileged-extension/blob/HEAD/README.md).
  Nytt i 1.4:
  - En omfattande omarbetning av listan ”Versioner” i vyn med appinformation
    och många andra gränssnittsförbättringar, tack vare den nya
    bidragsgivaren [@wsdfhjxc](https://gitlab.com/wsdfhjxc)
  - Rättad navigering med tangentbord och styrkors på många ställen, tack
    vare den nya bidragsgivaren [@doeffinger](https://gitlab.com/doeffinger)
  - Visa knappen ”Öppna” när media har installerats och kan visas
  - Lägg till en delningsknapp i ”Installerade appar” för att exportera en
    CSV-lista
  - Lägg till en klickbar lista över APK-filer på HTML-indexsidan för
    närhetsutbyte
  - Försök hämta indexet på nytt från speglar
  - Rätta ”Skicka F-Droid via Bluetooth” på nyare Android-versioner

* **[Kiwix](https://f-droid.org/packages/org.kiwix.kiwixmobile/)** är en
  läsare för [Wikipedia](https://www.wikipedia.org) i _offlineläge_. Version
  2.4 ger uppskattad hämtningstid, manuell ändring av lagringsplats,
  sortering av bokmärken och rättningar av flera fel, bland annat med
  externa [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital).

#### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** och kom ihåg
att tagga med **[#TWIF](https://floss.social/tags/twif)**. Du kan också
använda [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tidpunkt för bidrag till nästa TWIF är **torsdag** kl. 12.00
UTC.

Allmänna synpunkter kan också skickas via Mastodon. Om du vill prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet](https://forum.f-droid.org/)**.

#### Och till sist

Du kanske har märkt att märket ”Utvald” har fått ny design och att TWIF har
fått de nya märkena ”Större uppdatering” och ”F-Droid”. Vi vill gärna höra
vad du tycker om både själva idén och utseendet. Dela gärna dina tankar!
