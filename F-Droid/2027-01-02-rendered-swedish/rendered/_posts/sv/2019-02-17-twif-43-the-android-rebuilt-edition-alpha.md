---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 43
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 15
number_of_beta_updated_apps: 3
number_of_downgraded_apps: 0
number_of_removed_apps: 1
number_of_updated_apps: 69
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 43: Upplagan om Android Rebuilt (alfa)'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om den första alfaversionen av android-rebuilds,
F-Droids prestanda och Izzys ärendesortering. Det finns **{{
page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}**
uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Första alfaversionen av android-rebuilds finns nu

Den första alfaversionen av förrådet android-rebuilds för sdkmanager finns
nu:
[https://mirror.f-droid.org/android-free/repository/repository.xml](https://mirror.f-droid.org/android-free/repository/repository.xml)

Det här är en version av alla komponenter i Android SDK som har byggts från
fri programvara, utförd av **[@beuc](https://gitlab.com/beuc)**. Se
[https://forum.f-droid.org/t/call-for-help-making-free-software-builds-of-the-android-sdk/](https://forum.f-droid.org/t/call-for-help-making-free-software-builds-of-the-android-sdk/).

Målet är att appar ska kunna använda det här i stället för maven.google.com
och alla Googles paket. Det är i ett mycket tidigt alfastadium, så vad som
helst kan ändras eller sluta fungera just nu.

### F-Droids prestanda

**[@krombel](https://forum.f-droid.org/u/krombel)** undersöker varför F-Droid är långsamt, så att vi vet vad som behöver förbättras. Preliminära resultat

* DNS och ping fungerar i allmänhet bra
* fdroid\_us är i genomsnitt tillgänglig 88 % av tiden
* fdroid\_de är under samma tidsperiod tillgänglig 64 % av tiden
* Svarstiderna är ganska bra på nätterna (kl. 1–7 tysk tid), särskilt
  kl. 4–7 direkt efter en indexuppdatering som innehåller ofta använda
  appar, men dagtid är prestandan i allmänhet dålig, med svarstider vid
  pingning på över 10 sekunder

Du kan titta på [den här
instrumentpanelen](https://monitor.msg-net.de/d/kXzI4Jliks/worldping-endpoint-f-droid-org?orgId=2&from=now%2Fw&to=now&refresh=1m)
för ”den här veckan hittills” eller prova andra inställningar.

### Izzys ärendesortering

**[@Izzy](https://forum.f-droid.org/u/izzy)** är klar med ärendesorteringen, och både ärenden och sammanslagningsförfrågningar är nu i mycket bättre ordning i såväl [fdroiddata](https://gitlab.com/fdroid/fdroiddata) som [rfp](https://gitlab.com/fdroid/rfp). Resten av veckan har han rensat sitt förråd. Han tog bort en mängd appar (de flesta hade alldeles för många spårare, andra hade ”flyttat” till det ”officiella förrådet”), markerade andra som ”underhålls inte längre” och rättade upp uppgifterna om oönskade funktioner, så kallade Anti-Features, som i vissa fall kunde tas bort …

### Webbplatssökningen har uppdaterats

**[@uniq](https://chaos.social/@uniq)** arbetade med sökningen på vår webbplats den här veckan, rättade några mindre fel och genomförde den sedan länge väntade uppgraderingen till Django 2. Han har också börjat föra en [ändringslogg](https://gitlab.com/fdroid/fdroid-website-search/blob/master/CHANGELOG.md).

### Nya appar

* **[SUSI.AI](https://f-droid.org/packages/ai.susi/)**: Susi AI är en
  intelligent personlig assistent.
* **[EVE Mining Calc](https://f-droid.org/packages/com.GTP.eveminer/)**:
  Hjälpverktyg för gruvdrift i EVE Online.
* **[kboard](https://f-droid.org/packages/com.adgad.kboard/)**: Ett
  programmerbart tangentbord för Android som låter dig skicka fraser,
  Lenny-ansikten, makron och data från internet med ett enda tryck!
* **[MultiVNC](https://f-droid.org/packages/com.coboltforge.dontmind.multivnc/)**:
  En VNC-visare med målet att vara lättanvänd och snabb.
* **[TalkBack](https://f-droid.org/packages/com.google.android.accessibility.talkback/)**:
  Tillgänglighetsförbättringar.
* **[Streak Alarm](https://f-droid.org/packages/com.iatfei.streakalarm/)**:
  Påminner dig om dina pågående Snapchat-sviter.
* **[SQLiteViewer](https://f-droid.org/packages/com.orpheusdroid.sqliteviewer/)**:
  En enkel visare för SQLite-databaser.
* **[Simple Draw
  Pro](https://f-droid.org/packages/com.simplemobiletools.draw.pro/)**:
  Pro-versionen som ersätter
  **[Draw](https://f-droid.org/wiki/page/com.simplemobiletools.draw)**. Läs
  vidare
  [här](https://github.com/SimpleMobileTools/Simple-Gallery/issues/1074) för
  hela historien om vad ”Pro” innebär.
* **[Stop-o-Moto](https://f-droid.org/packages/de.digisocken.stop_o_moto/)**:
  Skapa GIF- och videofiler genom att ta enstaka bilder.
* **[Classical Music
  Scanner](https://f-droid.org/packages/de.kromke.andreas.mediascanner/)**:
  Hjälpprogram för musikspelarna Unpopular och Opus 1.
* **[Bépo clavier
  externe](https://f-droid.org/packages/fr.bepo.clavierexterne/)**: Bépo för
  externt tangentbord.
* **[Pi-hole Droid](https://f-droid.org/packages/friimaind.piholedroid/)**:
  Inofficiell klient som ansluter till din Pi-hole för att visa diagram och
  statistik.
* **[DSBDirect](https://f-droid.org/packages/godau.fynn.dsbdirect/)**:
  Åtkomst till AVH Schweinfurts DSB-tavla.
* **[cone](https://f-droid.org/packages/info.tangential.cone/)**: Verktyg
  för att mata in data i klartextformatet Ledger för bokföring.
* **[POuL BITS](https://f-droid.org/packages/org.poul.bits.android/)**

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.featured }}
  **[Nextcloud](https://f-droid.org/packages/com.nextcloud.client/)** har
  [uppdaterats](https://github.com/nextcloud/android/blob/HEAD/CHANGELOG.md)
  till version 3.5.0. Höjdpunkterna är ny Material-design och uppladdning i
  delar beroende på anslutningen (10 MB via wifi, 1 MB via mobilnätet). Nu
  kan du ladda upp en nyss tagen bild direkt till valfri mapp. Integrationen
  med Document Provider har också utökats så att den fungerar fullt ut. Du
  kan till exempel skapa och spara text direkt från en redigerare utan att
  starta Nextcloud-appen. Alla hämtade filer uppdateras dessutom av ett
  bakgrundsjobb var femtonde minut när du använder wifi, så att du alltid
  har den senaste kopian. Därmed är den gamla inställningen ”Behåll
  synkroniserad” föråldrad.

* **[App
  Launcher](https://f-droid.org/packages/com.simplemobiletools.applauncher/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-App-Launcher/blob/HEAD/CHANGELOG.md)
  från 4.1.1 till 5.0.1. Objektvalet har skrivits om helt internt och nu
  krävs minst Android 5.0.

* **[Simple Calendar
  Pro](https://f-droid.org/packages/com.simplemobiletools.calendar.pro/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-Calendar/blob/HEAD/CHANGELOG.md)
  till 6.3.0 med standardinställningar för starttid, längd och händelsetyp
  för nya händelser, möjlighet att importera och exportera inställningar
  samt rättningar av några mindre fel.

* **[piggybudget](https://f-droid.org/packages/de.php_tech.piggybudget/)**
  [uppdaterades](https://github.com/pmiddend/piggybudget/releases) från 1.0
  till 2.1 med ett helt omarbetat, färgglatt gränssnitt, en klickbar
  trepunktsmeny för poster i transaktionshistoriken och visning av veckodag
  i historiken.

* **[StreetComplete](https://f-droid.org/packages/de.westnordost.streetcomplete/)**
  [uppdaterades](https://github.com/westnordost/StreetComplete/releases)
  från 9.0 till 10.0. Tidigare dolda uppdrag kan nu visas igen i
  inställningarna. Alla alternativ av typen ”annat svar” som leder till en
  ny dialogruta slutar nu med ”…”. Formuleringen i uppdraget om högsta
  hastighet har förtydligats, alternativen i gröduppdraget sorteras nu efter
  nya data från FN:s FAO och uppdraget om taktila plattor vid
  busshållplatser visas nu även för linjeobjekt. För element som inte ligger
  i gatunivå, exempelvis en butik, visas nu också vilket våningsplan de
  finns på.

* **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.72.0 till
  1.73.0 med stöd för Friendica (begränsat av Friendicas API), stöd för
  Chromebook och flera felrättningar.

* **[Tremotesf](https://f-droid.org/packages/org.equeim.tremotesf/)**
  [uppdaterades](https://github.com/equeim/tremotesf-android/blob/HEAD/CHANGELOG.md)
  från 1.8.5 till 1.9.0. Appen kommer nu ihåg hämtningsmappar och visar dem
  i rullgardinsmenyn när du lägger till en torrent eller ändrar plats. Det
  finns också ett kompakt visningsläge för torrenter, ett alternativ för att
  visa torrentnamn på flera rader och möjlighet att byta namn på torrenter
  direkt från snabbmenyn eller menyn på egenskapsskärmen.

* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)**
  [uppdaterades](https://gitlab.com/gdroid/gdroidclient/tags) till 0.8.0 med
  möjlighet att recensera och kommentera appar via Mastodon!

* **[Tasks](https://f-droid.org/packages/org.tasks/)**
  [uppdaterades](https://github.com/tasks/tasks/blob/HEAD/CHANGELOG.md) från
  6.4.5 till 6.5.2 med bättre precision i aviseringarna, förbättrad
  prestanda och många felrättningar och uppdaterade översättningar.

* **[Telegram](https://f-droid.org/packages/org.telegram.messenger/)**
  [uppdaterades](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/blob/HEAD/Changelog.md)
  från 5.2.1 till 5.3.1 med oskärpe- och rörelseeffekter i
  chattbakgrunder. Du kan välja egna bakgrundsfärger och lägga på mönster,
  söka efter nya bakgrunder efter färg eller ämne, dela och ställa in
  bakgrunder via länkar som fungerar på alla plattformar och använda samma
  bakgrunder på dina andra enheter. Det finns också ett urval nya
  bakgrunder.

* **[UserLAnd](https://f-droid.org/packages/tech.ula/)**
  [uppdaterades](https://github.com/CypherpunkArmory/UserLAnd/releases) från
  2.2.1 till 2.3.4 med robustare kraschloggning för felsökning, inledande
  stöd för XSDL på enheter med Android äldre än 9.0, flera rättade krascher,
  robustare validering av användarnamn för nya filsystem och korrekt visning
  av orsaken när hämtningar misslyckas.

### Betauppdateringar

Följande uppdateringar föreslås inte automatiskt om du inte har aktiverat
”Instabila uppdateringar” i F-Droid-appens inställningar, men du kan fälla
ut fliken ”Versioner” och installera dem manuellt. De är märkta som beta av
en anledning. Fortsätt på egen risk.

* **[Pix-Art Messenger](https://f-droid.org/packages/de.pixart.messenger/)**
  [uppdaterades](https://github.com/kriztan/Pix-Art-Messenger/blob/HEAD/CHANGELOG.md)
  från 2.1.5 till 2.2.0 beta (2019-02-10)

* **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  [uppdaterades](https://github.com/siacs/Conversations/blob/HEAD/CHANGELOG.md)
  från 2.3.12+fcr till 2.4.0-beta+fcr:
  * Ny funktion för säkerhetskopiering och återställning
  * Tydlig skillnad mellan privata gruppchattar och offentliga kanaler
  * Omarbetad deltagarvy för gruppchattar och kanaler
  * Omarbetat flöde för att skapa en kontakt, gruppchatt eller kanal i vyn
    Starta konversation

* {{ page.fdroid }}
  **[F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/)**
  [uppdaterades](https://gitlab.com/fdroid/fdroidclient/raw/HEAD/CHANGELOG.md)
  från 1.5.1 till 1.6-alpha0

### Borttagna appar

* **[Draw](https://f-droid.org/wiki/page/com.simplemobiletools.draw)**
  flyttades till arkivet eftersom det har ersatts av **[Simple Draw
  Pro](https://f-droid.org/packages/com.simplemobiletools.draw.pro/)**.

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
