---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 45
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 2
number_of_beta_updated_apps: 3
number_of_downgraded_apps: 0
number_of_removed_apps: 2
number_of_updated_apps: 64
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 45: Bättre lokalisering och snabbare nyheter'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om lokaliseringsförbättringar i F-Droids förråd,
att F-Droids nyhetsavdelning bryts ut, en tysk artikel om hur du skaffar ett
eget F-Droid-förråd och att Calendar Notifications Plus har dragits tillbaka
från Play Butik. Det finns **{{ page.number_of_added_apps }}** nya och **{{
page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Bättre lokalisering i F-Droids förråd

Som en del av Linguine-bidraget har [Weblate](https://weblate.org) infört
stöd för F-Droid/Fastlane för metadata med appbeskrivningar. Det gör det
mycket enkelt att lägga till översättningar utan extra
konverteringssteg. **[@\_hc](https://forum.f-droid.org/u/hans)** har
fördjupat sig i lokaliseringsflödet och flyttat flera appar till det nya
arbetssättet, däribland själva F-Droid-appen.

### F-Droids nyhetsavdelning bryts ut

**[@nicoalt](https://forum.f-droid.org/u/nicoalt)** har ordnat värdtjänsten och **[@\_hc](https://forum.f-droid.org/u/hans)** har ordnat synkroniseringen, så [news.f-droid.org](https://news.f-droid.org) är nu igång i betaversion! Under de kommande veckorna ska vi konvertera de befintliga nyhetsinläggen till Hugo, färdigställa webbplatsen och integrera den sömlöst i huvudwebbplatsen.

Fördelarna är tätare och snabbare uppdateringar. Tidigare behövde nyheterna
gå igenom en godkännandeprocess och sedan vänta på nästa indexuppdatering
innan de blev synliga, vilket kunde ta flera dagar. Nu blir de tillgängliga
inom ungefär en minut efter publicering.

Webbplatsen uppdateras redan, och om du vill få de senaste nyheterna så
tidigt som möjligt kan du lägga in
[https://news.f-droid.org/index.xml](https://news.f-droid.org/index.xml) i
din RSS-läsare.

### Tysk artikel om hur du skaffar ett eget F-Droid-förråd med Repomaker

Den tyska versionen av den tredje F-Droid-artikeln av
**[@Izzy](https://forum.f-droid.org/u/izzy)** kommer på söndag (den 3
mars). Den engelska artikeln finns redan på nätet. Om du alltid har velat
veta hur du skaffar ett alldeles eget F-Droid-förråd, ta en titt på
följande:

[Ditt eget F-Droid-förråd med Repomaker](https://android.izzysoft.de/articles/named/fdroid-intro-3) (engelska/tyska, språket identifieras automatiskt)
<!-- Note to German translator: German title is "Eigenes F-Droid Repository mit Repomaker erstellen und verwalten" -->

### Calendar Notifications Plus dras tillbaka från Play Butik

Utvecklaren av **[Calendar
Notifications](https://f-droid.org/packages/com.github.quarck.calnotify/)**
har [dragit tillbaka appen från Google
Play](https://www.reddit.com/comments/auiv3b), men låter den finnas kvar på
F-Droid

> I går insåg jag att Play Butik på sistone har varit en ständig källa till stress. Och för vad? För en app som jag utvecklar för nöjes skull och inte tjänar ett öre på. De senaste ändringarna i SDK/API har tvingat mig att ta bort eller ändra funktioner som folk tyckte om, och de skyllde på mig i stället för på Google.

### Nya appar

* **[LASKmobile](https://f-droid.org/packages/com.rfo.LASKmobile/)**: App
  för datainmatning till fältregistret LASK.
* **[Mozc for
  Android](https://f-droid.org/packages/org.mozc.android.inputmethod.japanese/)**:
  Japansk inmatningsmetod.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[EteSync](https://f-droid.org/packages/com.etesync.syncadapter/)**
  synkroniserar personlig information säkert med totalsträckskryptering för
  Android, datorn och webben. (Du behöver antingen ett betalkonto eller en
  egen server.) Appen
  [uppdaterades](https://github.com/etesync/android/blob/HEAD/ChangeLog.md)
  från 1.2.0 till 1.2.2 med rättningar av inställningen för
  ändringsaviseringar och en krasch vid synkronisering för vissa användare.

* {{ page.major }}
  **[openScale](https://f-droid.org/packages/com.health.openscale/)**, en
  app för att följa vikt och kroppsmått med stöd för Bluetooth-vågar,
  [uppdaterades](https://github.com/oliexdev/openScale/releases) från 1.9.3
  till 2.0.1
  * Ersatte biblioteket HelloCharts med MPAndroidChart
  * Lade till ett alternativ för att visa eller dölja diagramförklaringen
  * Ersatte tabellvyn för förra veckans eller månadens statistik med ett
    radardiagram
  * Lade till ett alternativ för rullande diagram
  * Lade till en diagrammarkör och en markörmeny för linjediagram
  * Lade till ett alternativ för att visa eller dölja Y-axeln
  * Ändra indikatorns färg beroende på om din vikt närmar sig eller
    avlägsnar sig från målet
  * Rättade ett aviseringsfel för Android O
  * Förenklade Bluetooth-tillståndshanteringen för bättre kommunikation
  * Begär åtkomst till exakt platsinformation, vilket även omfattar åtkomst
    till ungefärlig plats
  * Inaktiverade den linjära regressionslinjen
  * Rättade färgerna på Y-axeln och tabellikonerna
  * Rättade ett widgetfel

* **[Indigenous](https://f-droid.org/packages/com.indieweb.indigenous/)**,
  en IndieWeb-klient för Micropub och Microsub,
  [uppdaterades](https://github.com/swentel/indigenous-android/releases)
  från 0.31 till 0.33 med möjlighet att hantera kanaler och flöden samt stöd
  för att skicka platsnamn. Den flytande åtgärdsknappen i vyn för hantering
  av kanaler och flöden flyttades till åtgärdsfältet.

* {{ page.featured }}
  **[Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)** är en
  Mastodon-klient. Det här är en stor
  [uppdatering](https://github.com/tuskyapp/Tusky/releases) från 4.1 till
  5.1 med för många ändringar för att lista. Se
  [versionsinformationen](https://github.com/tuskyapp/Tusky/releases/tag/v5.0)
  för ändringar och skärmbilder.

* **[miniVector](https://f-droid.org/packages/com.lavadip.miniVector/)** och
  **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)**
  [uppdaterades](https://github.com/vector-im/riot-android/blob/HEAD/CHANGES.rst)
  båda till 0.8.23 med nytt utseende och stöd för säkerhetskopiering av
  nycklar! Se även [miniVectors
  ändringslogg](https://github.com/LiMium/mini-vector-android/blob/HEAD/CHANGES.rst).
  Andra förbättringar omfattar:
  * Stöd för delad skärm (#1832)
  * Aktivera autofokus när en bild tas med kameran (#2831)
  * Omorganiserade aviseringsinställningar och lade till felsökning av
    Bing-regler
  * Bytte namn från Redact till Remove för att motsvara riot/web (#2871)
  * Tog bort åtgärden för hämtning vid långt tryck i medievisaren (#2882)
  * Färger på avsändarnas namn i rum
  * Tog bort betavarningen för totalsträckskryptering (#2946)

* **[Vinyl](https://f-droid.org/packages/com.poupa.vinylmusicplayer/)**, en
  lätt och smidig musikspelare med Material Design,
  [uppdaterades](https://github.com/AdrienPoupa/VinylMusicPlayer/blob/HEAD/CHANGELOG.md)
  från 0.19.2 till 0.20.1. Nu går det att sortera låtar och album efter
  datum, låttiteln kan rullas horisontellt, låtar kan tas bort ur kön genom
  att svepa och appen kan skriva till SD-kort via SAF-API:et.

* **[piggybudget](https://f-droid.org/packages/de.php_tech.piggybudget/)**,
  en app för att följa utgifter,
  [uppdaterades](https://github.com/pmiddend/piggybudget/releases) till 2.2
  med stöd för att exportera hela transaktionshistoriken till CSV och omvänt
  importera CSV-filer till piggybudget.

* **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  [uppdaterades](https://github.com/siacs/Conversations/blob/HEAD/CHANGELOG.md)
  från 2.3.12+fcr till 2.4.1+fcr med en ny funktion för säkerhetskopiering
  och återställning, tydligare skillnad mellan privata gruppchattar och
  offentliga kanaler, en omarbetad deltagarvy för gruppchattar och kanaler
  samt ett omarbetat flöde för att skapa en kontakt, gruppchatt eller kanal
  i vyn Starta konversation.

* **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**, en
  mångsidig klient för ActivityPub-baserade plattformar (Mastodon, Pleroma,
  PeerTube, GNU Social och Friendica),
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) till 1.75.0 med
  annonsblockerare för den inbyggda webbläsaren, en förnyad och förenklad
  inloggningssida som automatiskt känner av instanstypen, layouten ”Console
  mode”, möjlighet att kopiera inläggs webbadresser till urklipp och
  tidsbegränsad tystning från alla menyer med alternativet att tysta.

* **[UserLAnd](https://f-droid.org/packages/tech.ula/)**
  [uppdaterades](https://github.com/CypherpunkArmory/UserLAnd/releases) från
  2.3.4 till 2.3.7 med stöd för kontinuerlig distribution, en uppmaning till
  användare att recensera appen och en rättning av länken ”Getting started”.

### Borttagna appar

* **[CACertMan](https://f-droid.org/wiki/page/info.guardianproject.cacert)**
  flyttades till arkivet eftersom det helt saknar underhåll. (Inga
  uppdateringar sedan 2011.)

* **[FiSSH](https://f-droid.org/wiki/page/science.iodev.fissh)** flyttades
  till arkivet eftersom upphovspersonen tydligen inte längre vill publicera
  det på F-Droid. Ingen anledning angavs.

{{ page.number_of_removed_apps }} appar togs bort.

### Tips och synpunkter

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
