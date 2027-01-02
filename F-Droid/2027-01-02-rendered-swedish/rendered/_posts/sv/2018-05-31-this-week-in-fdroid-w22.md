---
author: Coffee
authorWebsite: https://forum.f-droid.org/u/coffee
layout: post
title: 'Den här veckan i F-Droid, vecka 22'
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

* Vi har inte fått in fler bidrag till vår [ikonutmaning för
  Fennec](https://forum.f-droid.org/t/new-icon-for-fennec-f-droid/2810) den
  här veckan. Vi tar emot bidrag till söndagen den 10 juni kl. 24.00 UTC och
  inleder därefter omröstningen. Om du arbetar på något som du ännu inte har
  skickat in, se till att bli klar och skicka in det före dess.

* [Rudloff](https://forum.f-droid.org/u/rudloff) har förberett ännu fler
  appar som ska läggas till i F-Droid. Han har dock påpekat att de ”enkla”
  apparna börjar ta slut. Det blir allt svårare att lägga till fler projekt
  eftersom det krävs mer arbete för att de ska kunna byggas på vår
  byggserver. Vi behöver alltid mer hjälp med detta. Det finns fortfarande
  245 öppna ärenden i [Requests For
  Packaging](https://gitlab.com/fdroid/rfp/issues) för dig att ta itu med.

* [_hc](https://forum.f-droid.org/u/hans) arbetar med att lägga till två
  byggvarianter, ”full” och ”basic”, i
  [fdroidclient](https://gitlab.com/fdroid/fdroidclient). Varianten ”full”
  blir F-Droid som du känner det, medan ”basic” blir en så liten version som
  möjligt. Det bör göra det enklare att skapa [versioner med eget
  varumärke]({{ site.baseurl }}/docs/Whitelabel_Builds/) av F-Droid. Därmed
  kommer [F-Droid Light](https://gitlab.com/fdroid/fdroidclient/issues/48)
  inom räckhåll för alla Android-utvecklare som har lite tid att skapa en
  enkel listvy för att hitta appar att installera.

* Vi börjar betatesta speglar av det officiella
  [F-Droid-förrådet](https://f-droid.org/packages/). Vi har en server som
  tar emot de officiella överföringarna från F-Droid. Därifrån delas
  innehållet vidare via rsync. När detta är klart kan vem som helst driva
  ”sekundära” speglar efter eget önskemål. Om någon vill driva en offentlig
  spegel och delta i betatestet, kontakta gärna
  [_hc](https://forum.f-droid.org/u/hans).

* Du kanske inte känner till det, men hälften av dessa punkter kommer från
  vårt [veckovisa onlinemöte för
  bidragsgivare](https://gitlab.com/fdroid/fdroidclient#irc) på IRC. Om du
  bidrar till F-Droid är du välkommen att ansluta till #fdroid-dev på
  [Freenode](https://freenode.net/) och delta! Mötena börjar varje [torsdag
  kl. 11.30
  UTC](https://www.wolframalpha.com/input/?i=next+thursday+11:30+AM+UTC).

  Alla andra är välkomna att lyssna, antingen via valfri klient eller via [arkivet](https://botbot.me/freenode/fdroid-dev/) som uppdateras i realtid. Visa hänsyn till att detta är ett möte för dem som faktiskt bidrar. Se slutet av inlägget för allmänna frågor och synpunkter.

  Rummet är också länkat till Matrix via [#freenode_#fdroid-dev:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org).

#### Nyheter från gemenskapen

* Om du inte redan har hört det har [Huawei i tysthet slutat tillhandahålla
  upplåsningskoder för
  starthanteraren](https://www.xda-developers.com/huawei-stop-providing-bootloader-unlock-codes/).
  Det innebär att nyutsläppta enheter inte alls kommer att kunna låsas
  upp. Om du tror att du någon gång vill låsa upp din äldre enhet bör du
  begära en kod så snart som möjligt. När du läser detta har du högst 50
  dagar på dig. Tack för förståelsen.

#### Nya appar

* [BookList](https://f-droid.org/packages/com.ames.books/): Inofficiell
  visare för Google Books
* [ShellMS](https://f-droid.org/packages/com.android.shellms/): Skicka sms
  via Android SDK
* [TEdit](https://f-droid.org/packages/com.atr.tedit/): En enkel
  textredigerare
* [SecondScreen](https://f-droid.org/packages/com.farmerbb.secondscreen.free/):
  Bättre skärmspegling
* [twitlatte](https://f-droid.org/packages/com.github.moko256.twitlatte/):
  Klient för Twitter, Mastodon och Pleroma
* [Hoplite
  Keyboard](https://f-droid.org/packages/com.philolog.hoplitekeyboard/): Ett
  tangentbordstillägg för att skriva på polytonisk grekiska
* [BatteryCalibration](https://f-droid.org/packages/de.perflyst.batterycalibration/):
  Kalibrera batteriet
* [Föhnix](https://f-droid.org/packages/foehnix.widget/): Väderwidgeten
  Foehnix hjälper piloter att hålla koll på väderförhållandena
* [nitroxCalc](https://f-droid.org/packages/fr.cap_rel.fr.sagc_plongee.fr.nitroxCalc/):
  Nitroxkalkylator för dykning
* [Taskkeeper](https://f-droid.org/packages/io.gitlab.allenb1.todolist/):
  Håll reda på uppgifter
* [Apollo
  Trivia](https://f-droid.org/packages/net.jakevossen.apollotrivia/): Lär
  dig mer om Apollos månexpeditioner
* [NC Bookmark
  Viewer](https://f-droid.org/packages/org.lenchan139.ncbookmark/): En
  resurssnål visare för Nextcloud-bokmärken
* [Libreflix](https://f-droid.org/packages/org.libreflix.app/): Strömma och
  titta på oberoende filmer

#### Uppdaterade appar

Totalt uppdaterades 46 appar den här veckan. Här är höjdpunkterna:

* [NewPipe](https://f-droid.org/packages/org.schabi.newpipe/) uppdaterades
  till 0.13.4 för att kraschrapporteringen ska följa
  [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation).

* [Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/)
  4.1.1 ger flera förbättringar av användarupplevelsen och stabiliteten samt
  felrättningar.

* [Kore](https://f-droid.org/packages/org.xbmc.kore/) uppdaterades från
  v2.3.3 till v2.4.0. Kore™ är tänkt att vara en enkel, lättanvänd och snygg
  fjärrkontroll som låter dig styra ditt Kodi®/XBMC™-mediecenter från din
  Android™-enhet. Uppdateringen gör det möjligt att spela upp filmer lokalt
  på enheten och tillför en inställning för att hoppa stegvis i stället för
  att spola till en viss position, samt andra förbättringar och
  felrättningar.

* [Calendar
  Trigger](https://f-droid.org/packages/uk.co.yahoo.p1rpp.calendartrigger/)
  uppdaterades från 1.2.0 till 2.2 med stöd för ljud vid aviseringar,
  funktionen Nästa plats och möjlighet att spara och läsa in
  inställningar. Uppdateringen rättar också fel som orsakade krascher och
  flera mindre problem.

* [My Location](https://f-droid.org/packages/net.mypapit.mobile.myposition/)
  1.3.1 har en ny förgrundstjänst som försöker hämta positionen tills den
  hittas och ett modernare gränssnitt.

* Vi nämnde redan betaversionen förra gången, och nu har
  [OsmAnd~](https://f-droid.org/packages/net.osmand.plus/) 3.0.2 [äntligen
  släppts](http://osmand.net/blog?id=osmand-3-0-released). Version 3.0 har
  en helt ny resemeny som integrerar WikiVoyage-data, uppdaterad GPX-import
  och ett nytt sätt att starta prenumerationer. [Ta en
  titt!](http://osmand.net/blog?id=osmand-3-0-released)

* [Movie DB](https://f-droid.org/packages/org.notabug.lifeuser.moviedb/)
  fick en ny huvudversion i 2.0.0, även om uppdateringen främst innehåller
  felrättningar. De flesta funktioner som ursprungligen planerades för 2.0.0
  kom redan i 1.9.0. [Ändringsloggen finns
  här](https://notabug.org/nvb/MovieDB/releases).

* [Etar](https://f-droid.org/packages/ws.xsoh.etar/) 1.0.13 är här med stöd
  för att visa månkalender och högtider när språket är kinesiska. Ett
  [behörighetsfel](https://github.com/Etar-Group/Etar-Calendar/issues/249)
  som hindrade Etar från att starta efter första installationen på Android 6
  och senare har rättats, liksom många andra fel.

* [KeePassDroid](https://f-droid.org/packages/com.android.keepass/)
  nedgraderades till 2.2.2.4. Vi verkar ha hämtat en förhandsversion
  automatiskt. Den kraschar när databasen öppnas. Tekniska detaljer finns
  [här](https://github.com/bpellin/keepassdroid/issues/291).

Jag vill påpeka att vi hoppade över några appar som kunde ha varit med i
översikten eftersom jag inte hittade några ändringsloggar för dem. Om du
vill att din app ska uppmärksammas, se till att du _har_ ändringsloggar och
att de är länkade i F-Droids metadata eller finns i fastlane-format i ditt
förråd. Ännu bättre är att höra av dig om viktiga uppdateringar är på gång!
Se nedan.

#### Arkiverade och borttagna appar

Alla appar har hållits säkra och i gott skick den här veckan.

#### I nästa TWIF

Vad som hamnar i nästa TWIF är helt upp till dig! Det finns alldeles för
många appuppdateringar för att vi ska kunna hålla reda på alla, så vi
behöver din hjälp med att lyfta fram de intressantaste ändringarna. Vi hör
förstås gärna också om allt annat som på något sätt rör F-Droid.

Berätta gärna i [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på forumet
eller tagga ditt inlägg med [#fdroid](https://floss.social/tags/fdroid) på
Mastodon. (Nämn även
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) så att det säkert
når vår instans.) Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

Synpunkter? Prata med oss i #fdroid på [Freenode](https://freenode.net/), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade. Du kan också delta i diskussionen på
[forumet](https://forum.f-droid.org/), skriva till
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon
eller, om du absolut måste, [twittra till
oss](https://twitter.com/fdroidorg).
