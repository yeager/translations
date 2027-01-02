---
author: Coffee
authorWebsite: https://open.source.coffee
layout: post
title: 'TWIF 15 – F-Droid 1.3 presenteras'
---

Den här veckan i F-Droid 15, vecka 31, 2018

I det här numret berättar vi om släppet av F-Droid 1.3, reproducerbara
byggen av Briar och F-Droid-tröjorna som nu finns att köpa.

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

* Version 1.3 av appen **F-Droid** har släppts!
  [@\_hc](https://forum.f-droid.org/u/hans) har gjort en omfattande
  omarbetning av koden för att göra statusuppdateringarna mer
  tillförlitliga. Versionen rättar också många fel där fel knapp
  visades. Mer information finns
  [här](https://gitlab.com/fdroid/fdroidclient/blob/master/metadata/en-US/changelogs/1003050.txt).

  Fokus flyttas nu till förbättrat offlinestöd, inklusive utbyte via SD-kort och USB-OTG-enheter.

* En storskalig skräppostattack mot [Freenode](https://freenode.net) har
  pågått i flera dagar. Det innebär att vi har behövt skärpa säkerheten. Om
  du vill delta i våra kanaler måste du antingen [registrera ditt smeknamn
  hos Freenode](https://freenode.net/kb/answer/registration) eller gå med
  via Matrix. Kanalen är #fdroid på [Freenode](https://freenode.net) eller
  [#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
  på [Matrix](https://matrix.org). Om du använder Telegram når du också
  kanalen via [den här
  länken](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA).

#### Nyheter från gemenskapen

* Minns du hur vi i [TWIF vecka
  28](https://f-droid.org/2018/07/12/this-week-in-fdroid-w28.html) antydde
  att det kunde bli fråga om **F-Droid-tröjor**? Nu är motiven klara och vi
  kan meddela att [HELLOTUX](https://www.hellotux.com/) skickar ut några
  [fina F-Droid-plagg](https://www.hellotux.com/f-droid). För varje sålt
  plagg doneras 3 € till F-Droid.

* [@Grote](https://blog.grobox.de)
  [skriver](https://blog.grobox.de/2018/building-briar-reproducible-and-why-it-matters/)
  om processen att bygga [Briar](https://briarproject.org) reproducerbart
  och varför det är viktigt.

#### Nya appar

* [Fake Traveler](https://f-droid.org/packages/cl.coders.faketraveler/):
  Förfalska din position
* Tre nya språkpaket för
  [AnySoftKeyboard](https://f-droid.org/packages/com.menny.android.anysoftkeyboard/):
  [indonesiska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.indonesian/),
  [polska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.osspolish/)
  och
  [turkiska](https://f-droid.org/packages/com.anysoftkeyboard.languagepack.ossturkish/).
* [EDS Lite](https://f-droid.org/packages/com.sovworks.edslite/): Kryptering
  av virtuella diskar
* [dandelior\*](https://f-droid.org/packages/net.gsantner.dandelior/) är en
  version med nytt namn av
  [dandelion\*](https://f-droid.org/packages/com.github.dfa.diaspora_android/),
  en klient för det gemenskapsdrivna, distribuerade sociala nätverket
  diaspora\*. dandelior\* bygger helt på samma kod och resurser som
  dandelion\*, men ser annorlunda ut. Genom att installera både dandelion\*
  och dandelior\* kan du använda två konton samtidigt på samma enhet. Mer
  information finns i projektets [meddelande om
  lanseringen](https://gsantner.net/blog/project/2018/07/30/dandelior-released.html).
* [Web2PDF](https://f-droid.org/packages/org.dyndns.warenix.web2pdf/):
  ”_Ingen beskrivning, webbplats eller ämnen anges._” – GitHub

#### Uppdaterade appar

Totalt uppdaterades 42 appar den här veckan. Här är höjdpunkterna:

* [Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/),
  Mastodon-klienten, släppte version 2.3. Den innehåller en italiensk
  översättning, uppdaterade översättningar till andra språk, effektivare
  minnesanvändning vid bilduppladdning samt andra mindre förbättringar och
  rättningar.
* [Transportr](https://f-droid.org/packages/de.grobox.liberario/) 2.0.2
  lägger till datakällor för Ungern och Polen, rättar stödet för Finland,
  förbättrar automatisk komplettering av platser och rättar flera krascher.
* [DuckDuckGo Privacy
  Browser](https://f-droid.org/packages/com.duckduckgo.mobile.android/)
  uppdaterades från 5.7.2 till 5.7.5 med ett förbättrat utseende på
  introduktionsskärmarna och en rättning av en krasch.
* [μMath+](https://f-droid.org/packages/com.mkulesh.micromath.plus/) är
  världens första vetenskapliga grafritande räknare och funktionsritare för
  Android med ett arbetsbladsbaserat gränssnitt. Version 2.17.2 inför
  SI-enheter för information, logaritmisk skala för funktionsdiagram,
  utökade bildinställningar och en [adaptiv
  ikon](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)
  för Android 8 och senare.
* [Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/), en
  visare för foton och videor, uppdaterades från 4.3.5 till
  4.4.1. Uppdateringen har en omarbetad redigerare, låter dig dölja
  papperskorgen och döljer både uppspelnings- och pausknapparna efter två
  sekunder. Den förbättrar helskärmsbeteendet i immersivt läge och ger flera
  andra förbättringar av användarupplevelsen och stabiliteten.
* [Ring](https://f-droid.org/packages/cx.ring/) är en meddelandeapp för
  direktkommunikation mellan användare med stöd för röst- och videosamtal. I
  uppdateringen från 20180501 till 20180712 förbättrades push-aviseringar,
  hantering av misslyckade meddelanden, anslutning, IPv6-stöd, Android
  TV-stöd, kontakthantering och prestanda. Du kan nu skicka GIF-filer och
  bilder med tangentbordet. Stöd för HD 720p på Android TV och möjlighet att
  dela text och media från andra appar har lagts till. Många fel har också
  rättats.
* [Xearth](https://f-droid.org/packages/de.drhoffmannsoftware.xearth/), en
  levande bakgrundsbild av jorden, uppdateras igen efter ett uppehåll på
  nästan tre år. Tyvärr valde upphovspersonen att sänka versionskoden från
  2015100901 till 22. För att uppdatera kan du behöva avinstallera appen
  först eller installera uppdateringen via adb. Om du har aktiverat
  betauppdateringar i F-Droid-appen behöver du manuellt välja version 1.2-22
  i versionslistan.
* [DAVDroid](https://f-droid.org/packages/at.bitfire.davdroid/) version 2.0
  har släppts. DAVDroid är det främsta sättet för användare att synkronisera
  sin Nextcloud-kalender och sina kontakter till sina
  Android-telefoner. Version 2.0 ger en enorm prestandaökning, parallell
  bearbetning av resurser i flera trådar, bättre skalbarhet med lägre
  minnes- och batteriförbrukning och mindre nätverksanvändning samt
  förbättringar av gränssnittet! Fullständiga versionsanteckningar finns
  [här](https://forums.bitfire.at/post/10071).

#### Borttagna appar

* [Acastus](https://f-droid.org/wiki/page/me.dbarnett.acastus) flyttades
  till arkivet eftersom [tjänsten som appen är beroende av har lagts
  ned](https://gitlab.com/fdroid/fdroiddata/issues/1274).

#### I nästa TWIF

Det finns alldeles för många appuppdateringar för att hålla reda på alla, så
vi behöver din hjälp att lyfta fram de viktiga. Vi hör förstås gärna också
om allt du gör som på något sätt rör F-Droid.

Skicka tips till [@fdroidorg@floss.social](https://floss.social/@fdroidorg)
och kom ihåg att tagga med [#TWIF](https://floss.social/tags/twif). Eller
använd [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

Hörni! Vet ni vad som vore en bra idé? Att [föra en
ändringslogg](https://keepachangelog.com)! Finns det något intressant där
kan det rentav komma med i nästa nummer!

#### Synpunkter

Synpunkter? Du når oss på
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon. Vill
du prata kan du hitta oss i #fdroid på [Freenode](https://freenode.net), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på [forumet](https://forum.f-droid.org/).
