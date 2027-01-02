---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 50
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 4
number_of_beta_updated_apps: 2
number_of_downgraded_apps: 0
number_of_removed_apps: 0
number_of_updated_apps: 66
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 50: Första Twitch-appen i F-Droid'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret kommer Twire som första Twitch-app till F-Droid. Det finns
**{{ page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps
}}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Nya appar

* **[SINE Isochronic
  Entrainer](https://f-droid.org/packages/com.dosse.bwentrain.androidPlayer/)**:
  App för att stimulera hjärnvågor med isokrona toner.

* {{ page.featured }}
  **[Twire](https://f-droid.org/packages/com.perflyst.twire/)** är den
  första fria Twitch-webbläsaren och strömningsspelaren med öppen källkod
  som kommer till F-Droid. Funktioner:

  * Inloggning med Twitch-konto
  * Följ dina streamare
  * Läs och skriv i chatten
  * Egna teman (stöd för mörkt tema!)
  * Läge för enbart ljud
  * _…och mycket mer!_

* **[MPD](https://f-droid.org/packages/org.musicpd/)**: Ett flexibelt och
  kraftfullt serverprogram för att spela musik.

* **[Wikimedia Commons for
  Muzei](https://f-droid.org/packages/pro.rudloff.muzei.commons/)**

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[DAVx⁵](https://f-droid.org/packages/at.bitfire.davdroid/)**
  [uppdaterades](https://forums.bitfire.at/category/4/davdroid?tag=announcement)
  från 2.2.3.1-ose till 2.4-ose. Gränssnittets arkitektur har skrivits om
  helt för ökad stabilitet och snabbare respons. Gränssnittet har också
  förbättrats för att följa riktlinjerna för Material Design
  bättre. Hanteringen av skrivskyddade kontakter har förbättrats. Dessutom
  finns sedvanliga mindre förbättringar och felrättningar.

* **[Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)**
  [uppdaterades](https://github.com/tuskyapp/Tusky/releases) till 6.0 med
  följande förbättringar:

  * Tidslinjefiltren har flyttats till kontoinställningarna och
    synkroniseras med servern
  * Du kan nu ha en egen hashtag som flik i huvudgränssnittet
  * Det går nu att redigera listor
  * Säkerhet. Stödet för TLS 1.0 och TLS 1.1 har tagits bort och stöd för
    TLS 1.3 har lagts till på Android 6 och senare
  * Skrivvyn föreslår nu egna emojier när du börjar skriva
  * Ny temainställning för att följa systemets tema
  * Förbättrad tillgänglighet i tidslinjen
  * Tusky ignorerar nu okända aviseringar och kraschar inte längre av dem
  * Ny inställning. Du kan nu åsidosätta systemspråket och välja ett annat
    språk i Tusky

* **[Orgzly](https://f-droid.org/packages/com.orgzly/)**
  [uppdaterades](http://www.orgzly.com/changelog) till 1.7.2. Nu kan du
  sortera sökresultat efter händelsetid, kopiera markerade anteckningar och
  klippa ut, kopiera, flytta och byta anteckningsbok för flera anteckningar
  samtidigt.

* **[Simple File Manager
  Pro](https://f-droid.org/packages/com.simplemobiletools.filemanager.pro/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-File-Manager/blob/HEAD/CHANGELOG.md)
  till 6.2.0 med rekursiv sökning som även söker i undermappar.

* **[MIFARE Classic
  Tool](https://f-droid.org/packages/de.syss.MifareClassicTool/)**
  [uppdaterades](https://github.com/ikarus23/MifareClassicTool/raw/HEAD/CHANGELOG.txt)
  till 2.2.6. Det går nu att stänga av automatisk körning när en tagg
  upptäcks. Ett fel med nycklar som bara innehåller nollor rättades och
  PayPal-länkarna togs bort för att följa Googles betalningspolicyer. (Se
  ovan.)

* {{ page.major }}
  **[Vädret](https://f-droid.org/packages/fi.kroon.vadret/)** är en enkel
  väderapp för Sverige. I den här
  [uppdateringen](https://github.com/vadret/android/blob/HEAD/app/src/main/res/raw/changelog.md)
  från 0.1.8 till 1.0.0 har appen skrivits om helt med en ny ikon och ett
  nytt tema. Nu visas också tider för soluppgång och solnedgång samt
  vindriktning och vindhastighet. Navigeringen finns nu längst ned. En
  krasch vid skärmrotation har också rättats.

* **[FreshRSS](https://f-droid.org/packages/fr.chenry.android.freshrss/)**
  [uppdaterades](https://git.feneas.org/christophehenry/freshrss-android/blob/develop/CHANGELOG.md)
  från 1.0.1 till 1.1.0 med följande ändringar:

  * Svep för att växla mellan prenumerationsavsnitt
  * Sortera prenumerationer alfabetiskt i avsnittet Alla och efter
    inläsningsdatum för det senaste objektet i avsnittet Olästa
  * Dra ned för att uppdatera och synkronisera med servern
  * Lägg till animerade övergångar mellan vyer
  * Hämta och visa prenumerationernas ikoner
  * Lägg till avsnitt och avsnittsrubriker för prenumerationer
  * Lägg till en räknare vid avsnittet med olästa artiklar som visar det
    totala antalet
  * Bläddra bland flöden efter kategori
  * CSS för artikelvyn

* **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) till 1.78.0 med
  flera förbättringar av omröstningar och en förbättrad sökfunktion med
  sidindelning och flikar. Sökförbättringarna aktiveras om Mastodon-servern
  har minst version 2.8. Det finns också gränssnittsförbättringar när du
  skriver inlägg och en omarbetad medievy.

* **[DroidShows](https://f-droid.org/packages/nl.asymmetrics.droidshows/)**
  [uppdaterades](https://github.com/ltGuillaume/DroidShows/releases) till
  7.9.0. **Viktigt.** Den första starten efter uppdateringen tar en
  stund. Databasen måste struktureras om för de nya funktionerna. Ha
  tålamod. Övriga ändringar

  * Alternativ för att beräkna nästa avsnitt med utgångspunkt i det senast
    sedda avsnittet enligt markeringen
  * Lägg till ett avsnitt i kalendern genom att trycka på sändningsdatumet
  * Snabbmenyalternativ för att söka på FANDOM (Wikia) och Rotten Tomatoes
  * Inkludera tidsstämpel för markeringen Sedd
  * Skilj visuellt mellan aktuella och arkiverade serier i ”Sök serier”
  * Fästa serier är inte vita utan har en ”nål” bredvid sig
  * Visa inga korta popupmeddelanden vid automatiska säkerhetskopior
  * Inaktivera snabb rullning eftersom den stör snabbmenyn och seriefiltren
  * Visa fel vid databasuppdatering som korta popupmeddelanden och
    logcat-poster

* **[Easer](https://f-droid.org/packages/ryey.easer/)** kan automatiskt
  utföra många olika programmerbara åtgärder när vissa händelser
  upptäcks. Appen
  [uppdaterades](https://github.com/renyuneyun/Easer/blob/HEAD/CHANGELOG.md)
  till 0.7.3 med förbättrade välkomstsidor, en ny åtgärd,
  PlayMediaOperationPlugin, och andra förbättringar.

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
