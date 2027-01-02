---
author: Coffee
authorWebsite: https://forum.f-droid.org/u/coffee
layout: post
title: 'Den här veckan i F-Droid, vecka 21'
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

* Vi har nya bidragsgivare och behörigheter i
  GitLab. [Rudloff](https://forum.f-droid.org/u/rudloff) har nu
  **utvecklaråtkomst** till
  [data](https://gitlab.com/fdroid/fdroiddata).
  [Poussinou](https://forum.f-droid.org/u/poussinou) har behörigheten
  **reporter** (moderator) för
  [rfp](https://gitlab.com/fdroid/rfp).
  [Izzy](https://forum.f-droid.org/u/izzy) har behörigheten **reporter** i
  hela projektet. Vi hoppas att ändringarna gör det ännu snabbare att lägga
  till nya appar i F-Droid.

* [Rudloff](https://forum.f-droid.org/u/rudloff) är nu med i [teamet F-Droid
  Data](https://liberapay.com/F-Droid-Data) på
  [Liberapay](https://liberapay.com/), så att han kan få lite ersättning för
  allt sitt arbete.

* [_hc](https://forum.f-droid.org/u/hans) hjälper studenterna i [Debians
  GSoC](https://wiki.debian.org/SummerOfCode2018) att komma igång med
  [Android SDK Tools i
  Debian](https://wiki.debian.org/SummerOfCode2018/Projects/AndroidSdkToolsInDebian).
  Arbetet gynnar direkt F-Droid eftersom vår byggserver kör Debian.

* [Bubu](https://forum.f-droid.org/u/Bubu) och
  [mimi89999](https://forum.f-droid.org/u/mimi89999) har uppdaterat
  [SPDX-licensidentifierarna](https://spdx.org/licenses/), främst genom att
  tydligt skilja mellan `GPL-3.0-only` och `GPL-3.0-or-later`.

* [Bubu](https://forum.f-droid.org/u/Bubu) och
  [Tovok7](https://blog.grobox.de/) har arbetat med att få [reproducerbara
  byggen](https://reproducible-builds.org) att fungera för bland annat
  [Briar](https://briarproject.org/fdroid.html). De senaste nyheterna är att
  det nu fungerar. Håll utkik efter mer.

* **uniq** slutförde [dokumentationen för att skapa byggserverns
  basavbildning](https://staging.f-droid.org/docs/Build_Server_Setup/#creating-the-debian-base-box).

* **uniq** lade också grunden för att uppgradera vår byggserver till Debian
  _Stretch_, och vi kommer att experimentera med det under de kommande
  veckorna. När uppgraderingen är på plats blir det mycket enklare att bygga
  appar med många nativa beroenden, till exempel
  [VLC](https://f-droid.org/packages/org.videolan.vlc/),
  [Ring](https://f-droid.org/packages/cx.ring/) och
  [OsmAnd~](https://f-droid.org/packages/net.osmand.plus/).

* Du kanske har lagt märke till att inget arbete med anknytning till
  [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)
  nämnts. [Vi tar din integritet på allvar](https://f-droid.org/about/) och
  har alltid gjort det.

#### Nyheter från gemenskapen

Inga nyheter från den bredare gemenskapen den här veckan.

#### Nya appar

* [Notepad](https://f-droid.org/packages/com.farmerbb.notepad/): En enkel
  och avskalad anteckningsapp
* [Binaural
  Beats](https://f-droid.org/packages/com.github.axet.binauralbeats/): Hjälp
  vid meditation
* [Batch
  Uninstaller](https://f-droid.org/packages/com.saha.batchuninstaller/):
  Avinstallera flera appar samtidigt
* [Waistline](https://f-droid.org/packages/com.waist.line/): Kostnadsfri
  kaloriräknare och viktlogg
* [Reader for
  Pepper&Carrot](https://f-droid.org/packages/nightlock.peppercarrot/) [blev
  tillgänglig](https://peppercarrot.com/en/article441/android-e-reader-for-peppercarrot-by-imseaok)
  på F-Droid den här veckan. Det är en flerspråkig läsare för [webbserien
  Pepper & Carrot](https://peppercarrot.com), som har licensen
  [CC-BY](https://creativecommons.org/licenses/by/4.0/). Ta gärna en titt,
  den är [riktigt bra](https://peppercarrot.com/en/static2/philosophy).
* [Werewolf](https://f-droid.org/packages/org.secuso.privacyfriendlycardgameone/):
  Spela Varulv med dina vänner
* [TermBot](https://f-droid.org/packages/org.sufficientlysecure.termbot/):
  SSH-klient för smartkort

#### Uppdaterade appar

Totalt uppdaterades 54 appar den här veckan. Här är höjdpunkterna:

* **[MuPDF
  viewer](https://f-droid.org/packages/com.artifex.mupdf.viewer.app/) 1.13.0
  [rättar flera säkerhetsbrister](https://mupdf.com/news.html). Uppdatera så
  snart som möjligt.**

* [NetGuard](https://f-droid.org/packages/eu.faircode.netguard/) är
  tillbaka! Utvecklaren _tog bort all reklam och alla ofria beroenden_ för
  att enkelt följa
  [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation).
  Bra gjort! Mer information finns
  [här](http://forum.xda-developers.com/showpost.php?p=76586346&postcount=6915).

  Version 2.197 finns nu i huvudförrådet. Om du har använt GitHub-versionen för att kunna blockera värdar kan du exportera inställningarna, avinstallera den versionen, installera om från F-Droid, importera inställningarna igen och läsa in hosts-filen på nytt.

  **Viktigt**: Om du byter förlorar du eventuella premiumfunktioner som du har köpt.

* Betaversion 3.0 av
  [OsmAnd~](https://f-droid.org/packages/net.osmand.plus/) finns nu i
  förrådet, men installeras inte som standard. Om du vill prova den kan du
  fälla ut versionsfliken och installera den manuellt. Vi har inte fått
  några negativa rapporter hittills, men kom ihåg att det fortfarande är en
  betaversion!

* [Yalp Store](https://f-droid.org/packages/com.github.yeriomin.yalpstore/)
  [slutade
  fungera](https://forum.f-droid.org/t/yalp-store-not-able-to-get-apps-from-play-store/2906)
  på grund av Google. Version 0.41 finns nu i förrådet och bör lösa
  problemet.

* [Easer](https://f-droid.org/packages/ryey.easer/) är ett verktyg som
  automatiserar mycket, till exempel att stänga av Wi-Fi när du lämnar
  hemmet eller ställa in volymen när ett headset ansluts. Uppdateringen från
  0.6 till 0.6.2 ger några ändringar i gränssnittet, en händelse som utlöses
  när skärmen låses upp och rättningar av flera problem som fick appen att
  krascha.

#### Arkiverade och borttagna appar

Inga appar togs bort.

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
[forumet](https://forum.f-droid.org/), [skriva på
Mastodon](https://floss.social/@fdroidorg) eller, om du absolut måste,
[twittra till oss](https://twitter.com/fdroidorg).
