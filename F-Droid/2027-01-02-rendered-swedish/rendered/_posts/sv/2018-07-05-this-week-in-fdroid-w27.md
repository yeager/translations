---
author: Coffee
authorWebsite: https://open.source.coffee
layout: post
title: 'Den här veckan i F-Droid, vecka 27'
---

[F-Droid](https://f-droid.org/) är ett
[förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar
med öppen
källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en
[klient](https://f-droid.org/packages/org.fdroid.fdroid/) för att komma åt
det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att
skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt för fri
programvara som utvecklas av många bidragsgivare. Här är deras berättelse
från den gångna veckan.

#### F-Droids kärna

* Vi har nu Gradle 4.8 på byggservern, vilket får en del byggen att fungera.

* Vårt bygge av [OsmAnd~](https://f-droid.org/packages/net.osmand.plus/)
  blev ännu mer komplicerat, men innehåller nu ett modifierat bibliotek som
  rättar visningen av persiska teckensnitt. Stort tack till
  [Hague](https://gitlab.com/Hague) för arbetet.

* Det har varit en del problem vid publiceringen på sistone. Nya appar byggs
  men publiceras inte. Vi [arbetar med
  problemet](https://gitlab.com/fdroid/fdroidserver/issues/509).

#### Nyheter från gemenskapen

* [Quaap](http://quaap.com) säger att de har skapat artikeln ”My favourite
  apps on F-Droid” på
  [http://quaap.com/D/use-fdroid](http://quaap.com/D/use-fdroid). Den
  används främst för att sprida kunskap om F-Droid till personer som inte
  känner till fri programvara med öppen källkod. Ibland gör det stora
  utbudet av appar att folk undrar var de ska börja.

* Europaparlamentet har [röstat emot förslaget till ny
  upphovsrättslagstiftning](https://blog.mozilla.org/netpolicy/2018/07/05/copyrightplenary/),
  som skulle ha tvingat de flesta plattformar att införa obligatoriska
  uppladdningsfilter och krävt att webbplatser köpte en licens för att länka
  till nyhetssajter. Förslaget ska behandlas för omröstning igen i
  september.

#### Nya appar

* [AdGuard Content
  Blocker](https://f-droid.org/packages/com.adguard.android.contentblocker/):
  Blockera annonser i Yandex Browser och Samsung Internet
* [Flavordex](https://f-droid.org/packages/com.ultramegasoft.flavordex2/):
  En provningsdagbok för att hålla reda på sådant du har smakat. Den
  innehåller fördefinierade kategorier för öl, vin, whisky och förstås
  _kaffe_. Allt kan anpassas om ingen kategori passar dina behov.
* [Fairphone 1
  Launcher](https://f-droid.org/packages/community.fairphone.launcher/):
  Startprogram som ursprungligen utformades för Fairphone 1
* [Funktrainer](https://f-droid.org/packages/de.hosenhasser.funktrainer/):
  Öva inför det tyska radioamatörprovet

#### Uppdaterade appar

Totalt uppdaterades 49 appar den här veckan. Här är höjdpunkterna:

* Ännu en app har bytt
  paket-ID. [Flym](https://f-droid.org/packages/net.frju.flym/) bytte från
  [net.fred.feedex](https://f-droid.org/packages/net.fred.feedex/) till
  [net.frju.flym](https://f-droid.org/packages/net.frju.flym/). Lösningen är
  densamma som förra veckan. För att uppdatera och fortsätta få
  uppdateringar behöver du avinstallera och installera om
  [Flym](https://f-droid.org/packages/net.frju.flym/) en gång. Kom ihåg att
  exportera dina flöden som en OPML-fil innan du avinstallerar. Du kan också
  ha båda installerade tills den nya appen är inställd och fungerar som du
  vill.

* Appen [Wikipedia](https://f-droid.org/packages/org.wikipedia/) blev
  ungefär 5 MB mindre när bibliotek för arkitekturer som inte används
  uteslöts, tack vare [Bubu](https://forum.f-droid.org/u/Bubu).

* Startprogrammet
  [LaunchTime](https://f-droid.org/packages/com.quaap.launchtime/)
  uppdaterades till version 0.7.6 för att rätta några problem med Oreo och
  aktivera vissa Oreo-funktioner i beta, som genvägar som fästs på
  startskärmen.

* [AnySoftKeyboard](https://f-droid.org/packages/com.menny.android.anysoftkeyboard/)
  uppdaterades till 1.9.2055, liksom några av dess språkpaket, däribland
  [brasiliansk
  portugisiska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.brazilian/),
  [norska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.norwegian/),
  [spanska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.spain/)
  och
  [tjeckiska](https://f-droid.org/packages/org.herrlado.ask.languagepack.czech/).

* [twitlatte](https://f-droid.org/packages/com.github.moko256.twitlatte/)
  1.3.0 stöder nu TLS 1.2 på Android 4.4-enheter. Om du har en sådan och
  twitlatte inte kunde ansluta till din favoritinstans kan du prova appen
  igen. Andra förbättringar är att länkar kan öppnas i en extern webbläsare,
  att det valda kontot markeras i sidomenyn och att fel har rättats.

* [Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/)
  4.3.1 har en papperskorg, gruppering av medieminiatyrer efter olika
  kriterier samt flera förbättringar av gränssnittet och stabiliteten.

* [Tremotesf](https://f-droid.org/packages/org.equeim.tremotesf/) är ett
  fjärrgränssnitt för [BitTorrent-klienten
  Transmission](https://transmissionbt.com). Version 1.7.0 kan visa ledigt
  utrymme när du lägger till torrentfiler, stänga av aviseringar om
  slutförda hämtningar och avisera om tillagda
  torrentfiler. Donationsdialogrutan visas en gång två dagar efter
  installationen.

#### I nästa TWIF

Om du just har släppt en större uppdatering och vill att den ska
uppmärksammas här får du gärna höra av dig. Det finns alldeles för många
appuppdateringar för att hålla reda på alla, så vi behöver din hjälp att
lyfta fram de viktiga. Vi hör förstås gärna också om allt du gör som på
något sätt rör F-Droid!

Berätta gärna i [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på forumet
eller skriv till oss på
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) och tagga med
[#TWIF](https://floss.social/tags/twif). Sista tid för nästa TWIF är torsdag
kl. 12.00 UTC.

Synpunkter? Du når oss på
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon. Vill
du prata kan du hitta oss i #fdroid på [Freenode](https://freenode.net), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på [forumet](https://forum.f-droid.org/).
