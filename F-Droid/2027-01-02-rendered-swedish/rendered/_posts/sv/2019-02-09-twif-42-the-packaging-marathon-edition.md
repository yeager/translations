---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 42
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 45
number_of_beta_updated_apps: 4
number_of_downgraded_apps: 0
number_of_removed_apps: 0
number_of_updated_apps: 98
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 42: Upplagan om ett förpackningsmaraton'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret efterlyser vi hjälp med Debian Android Tools och berättar
om ett maraton för paketeringsförfrågningar. Det finns **{{
page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}**
uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Hjälp behövs med Debian Android Tools

Som du kanske vet försöker vi få in Debian Android Tools i Debian, så att
det blir möjligt att bygga Android-appar med enbart fri programvara och
öppen källkod från Debian. Två viktiga paket i paketuppsättningen Debian
Android Tools ser just nu ut att missa den nya Debian Buster-utgåvan. Med
din hjälp kan det fortfarande ändras! Läs vidare för detaljer …

Kärnan i problemet är att Buster använder Java 11 medan Androids AOSP-kodbas
fortfarande använder Java 8 och bara i vissa fall Java 9. Såvitt
**[@\_hc](https://forum.f-droid.org/u/hans)** kan bedöma skulle en ombyggnad
eller uppdatering av det nuvarande Stretch-paketet ge ungefär samma problem
där.

Hittills har **apo** från Java-teamet, **seamlik** från Java-/Android-teamen
och **[@\_hc](https://forum.f-droid.org/u/hans)** alla gjort många försök
att få något att fungera. Nu brottas de med detaljer i Java-byggen som ingen
av dem har hanterat tidigare. Därför efterlyser vi hjälp från någon med den
kunskapen. Just nu verkar vi behöva förstå de nya ”modulerna” i Java 9,
särskilt flaggan `--patch-module=` för javac och java.

Ärendet är brådskande eftersom [mjuk frysning (soft
freeze)](https://release.debian.org/buster/freeze_policy.html) börjar
tisdagen den 12 februari. Paket som inte finns i Testing senast på måndagen
kommer inte med i Buster!

Mer information, inklusive kontaktuppgifter, finns på
[https://lists.debian.org/debian-java/2019/01/msg00052.html](https://lists.debian.org/debian-java/2019/01/msg00052.html).

### Maraton för paketeringsförfrågningar

[Requests for Packaging](https://gitlab.com/fdroid/rfp) är kön för förslag
på nya appar till F-Droids huvudförråd. Den här veckan har
**[@Izzy](https://forum.f-droid.org/u/izzy)**,
**[@Rudloff](https://forum.f-droid.org/u/rudloff)**,
**[@Licaon\_Kter](https://forum.f-droid.org/u/Licaon_Kter)** och
**[@Relan](https://forum.f-droid.org/u/relan)** gått igenom gamla ärenden,
med **[@Izzy](https://forum.f-droid.org/u/izzy)** som ansvarig för
ärendesorteringen. De stängde nästan 40 % av alla öppna ärenden, och vi har
hela {{ page.number_of_added_apps }} nya appar att visa upp! 24 av dem lades
till på en enda dag!

### Nya appar

* **[Dart Checker](https://f-droid.org/packages/com.DartChecker/)**:
  Poängtavla och räknare för fysiska dartmatcher.
* **[Change
  Detection](https://f-droid.org/packages/com.bernaferrari.changedetection/)**:
  Följ automatiskt ändringar på webbplatser i bakgrunden.
* **[Space
  Trader](https://f-droid.org/packages/com.brucelet.spacetrader/)**: En
  portering av Palm OS-spelet med samma namn.
* **[MobilePauker++](https://f-droid.org/packages/com.daniel.mobilepauker2/)**:
  Lär dig intuitivt med övningskort och synkronisera lektionen med Dropbox.
* **[Monkeyboard Keystone
  Radio](https://f-droid.org/packages/com.freshollie.monkeyboard.keystoneradio/)**:
  Gränssnitt för Monkeyboard FM- och DAB/DAB+-radio.
* **[Darkness
  Immunity](https://f-droid.org/packages/com.github.axet.darknessimmunity/)**:
  En digital amulett mot mörker.
* **[Tinte
  Webcoms](https://f-droid.org/packages/com.halftough.webcomreader/)**:
  Läsare för utvalda webbserier.
* **[Status](https://f-droid.org/packages/com.james.status/)**: En ersättare
  för statusfältet som använder ett överlägg.
* **[AnkiEditor](https://f-droid.org/packages/com.jkcarino.ankieditor/)**:
  Ett avancerat insticksprogram för att redigera anteckningar i AnkiDroid.
* **[Limbo x86](https://f-droid.org/packages/com.limbo.emu.main/)**: En
  emulator som bygger på QEMU.
* **[FlashCards](https://f-droid.org/packages/com.quchen.flashcard/)**:
  Enkel app för minneskort som läser in CSV-filer.
* **[Repeat Me](https://f-droid.org/packages/com.samarthdesai.repeatme/)**:
  Schemalägg egna påminnelser med valfritt intervall.
* **[Slim
  Launcher](https://f-droid.org/packages/com.sduduzog.slimlauncher/)**: Ett
  minimalistiskt startprogram.
* **[Calculator
  Notification](https://f-droid.org/packages/com.tananaev.calculator/)**: En
  miniräknare i Androids aviseringspanel.
* **[OpenHub](https://f-droid.org/packages/com.thirtydegreesray.openhub/)**:
  En snabb och enkel GitHub-klient.
* **[k3pler](https://f-droid.org/packages/com.tht.k3pler/)**: Blockera
  nätverksanslutningar och analysera paket.
* **[HU Berlin Wi-Fi
  Installer](https://f-droid.org/packages/de.hu_berlin.eduroam/)**: Verktyg
  för att ställa in eduroam vid Humboldtuniversitetet i Berlin.
* **[DeuFeiTage](https://f-droid.org/packages/de.micmun.android.deufeitage/)**:
  Hitta tyska allmänna helgdagar per delstat och år.
* {{ page.featured }}
  **[SmsMatrix](https://f-droid.org/packages/eu.droogers.smsmatrix/)**:
  Appen gör telefonen till en brygga mellan sms och Matrix.
* **[Bhagavad Gita](https://f-droid.org/packages/eu.quelltext.gita/)**
* **[Brainstonz](https://f-droid.org/packages/eu.veldsoft.brainstonz/)**:
  Ett brädspel för två spelare.
* **[Hungarian
  Rings](https://f-droid.org/packages/eu.veldsoft.hungarian.rings/)**:
  Pusselspel.
* **[Kechi](https://f-droid.org/packages/eu.veldsoft.kechi/)**: Brädspel för
  två spelare.
* **[VitoshaPokerOdds](https://f-droid.org/packages/eu.veldsoft.vitosha.poker.odds/)**:
  En oddsberäknare för Texas hold’em som bygger på Monte Carlo-metoden.
* **[Easy
  Weather](https://f-droid.org/packages/github.vatsal.easyweatherdemo/)**:
  Enkel och snabb väderapp.
* **[ClipboardCleaner](https://f-droid.org/packages/io.github.deweyreed.clipboardcleaner/)**:
  Kontrollera och rensa urklippet.
* **[UnicodePad](https://f-droid.org/packages/jp.ddo.hotmist.unicodepad/)**:
  Skriv alla tecken i Unicode.
* **[GrowTracker](https://f-droid.org/packages/me.anon.grow/)**: Hjälper dig
  att registrera uppgifter om odling.
* **[Easy Diary](https://f-droid.org/packages/me.blog.korn123.easydiary/)**:
  En dagboksapp med fokus på användarupplevelsen.
* **[ykDroid](https://f-droid.org/packages/net.pp3345.ykdroid/)**:
  YubiKey-drivrutin för utmaning och svar via USB och NFC.
* **[Blitzortung Lightning
  Monitor](https://f-droid.org/packages/org.blitzortung.android.app/)**: Ger
  en överblick över det aktuella åskläget.
* **[Wikivoyage European
  Travels](https://f-droid.org/packages/org.kiwix.kiwixcustomwikivoyageeurope/)**:
  Offlineversion av resehandboken Wikivoyage för Europa.
* **[2048](https://f-droid.org/packages/org.secuso.privacyfriendly2048/)**:
  Försök nå 2048 i det här pusselspelet.
* **[Board Game
  Clock](https://f-droid.org/packages/org.secuso.privacyfriendlyboardgameclock/)**:
  En timer för brädspel som schack.
* **[Minesweeper](https://f-droid.org/packages/org.secuso.privacyfriendlyminesweeper/)**:
  Hitta och markera alla minor utan att utlösa dem.
* **[WiFi
  Manager](https://f-droid.org/packages/org.secuso.privacyfriendlywifimanager/)**:
  Hanterar enhetens Wi-Fi utifrån din plats.
* **[ZimLX](https://f-droid.org/packages/org.zimmob.zimlx/)**: Ett
  kraftfullt startprogram med smarta funktioner som gör enheten lättanvänd.
* **[Progress
  Tracker](https://f-droid.org/packages/pl.kuben.progressapp/)**: Följ
  framstegen i valfri aktivitet.
* **[Handy News
  Reader](https://f-droid.org/packages/ru.yanus171.feedexfork/)**:
  RSS-läsare med fullständigt offlinestöd för artiklar i fulltext med
  bilder.
* **[Riseup VPN](https://f-droid.org/packages/se.leap.riseupvpn/)**: Säker
  VPN-tjänst som bygger på Bitmask.
* **[Krautschlüssel](https://f-droid.org/packages/space.kraut.schluessel/)**
* **[Wifi QR Code
  Creator](https://f-droid.org/packages/tk.superl2.xwifi/)**: Visa
  wifi-inloggningsuppgifter och dela nätverk som QR-koder.
* **[FreeDCam](https://f-droid.org/packages/troop.com.freedcam/)**:
  Kameraapp.
* **[VirtualSoftKeys](https://f-droid.org/packages/tw.com.daxia.virtualsoftkeys/)**:
  En enkel och säker navigeringsfält med skärmknappar.
* **[eduroamCAT](https://f-droid.org/packages/uk.ac.swansea.eduroamcat/)**:
  Hjälpverktyg för att konfigurera eduroam.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[Scarlet Notes
  FD](https://f-droid.org/packages/com.bijoysingh.quicknote/)**
  [uppdaterades](https://github.com/BijoySingh/Scarlet-Notes/releases) från
  5.9.7 till 6.6.3 med ett nytt gränssnitt, ett nytt sökfält, möjlighet att
  synkronisera med en extern mapp och många andra ändringar och
  stabilitetsförbättringar.

* **[EteSync](https://f-droid.org/packages/com.etesync.syncadapter/)**
  [uppdaterades](https://github.com/etesync/android/blob/HEAD/ChangeLog.md)
  från 1.0.1 till 1.0.4 med förbättrad import av kontaktgrupper, uppdaterad
  signatur för händelseinbjudningar, mindre gränssnittsförbättringar, några
  färgrättningar och bättre stabilitet.

* **[Red Moon](https://f-droid.org/packages/com.jmstudios.redmoon/)**
  [uppdaterades](https://github.com/LibreShift/red-moon/blob/HEAD/app/src/main/assets/changelog.md)
  från 3.3.2 till 3.4.0 med preliminärt stöd för Android 8 och senare,
  _dessutom_ stöd för Android ända tillbaka till 4.0 (tidigare 4.2), mer
  intuitivt beteende när filter med samma namn sparas, nytt format för
  ändringsloggen, massor av uppdaterade översättningar och några
  felrättningar.

* **[miniVector](https://f-droid.org/packages/com.lavadip.miniVector/)**
  [uppdaterades](https://github.com/LiMium/mini-vector-android/blob/HEAD/CHANGES.rst)
  från 0.8.21 till 0.8.22b med en extra rättning av felet som gav en tom
  skärm på Android 4.x. Se **Riot** nedan för övriga ändringar.

* **[Forecastie](https://f-droid.org/packages/cz.martykan.forecastie/)**
  [uppdaterades](https://github.com/martykan/forecastie/releases) från 1.7.2
  till 1.9.1 med en adaptiv ikon, en dialogruta när platssökningen ger flera
  resultat och ändrad OWM-logik som använder stads-ID i stället för
  stadsnamn.

* **[Easy xkcd](https://f-droid.org/packages/de.tap.easy_xkcd/)**
  [uppdaterades](https://github.com/T-Rex96/Easy_xkcd/blob/HEAD/CHANGELOG.md)
  från 6.1.2 till 7.3 med nya övergångar till och från översiktsläget, ett
  nattema för AMOLED-skärmar, avdelare i extramenyn, en helt omskriven
  databas, ett nytt helskärmsläge som växlas genom att trycka på en
  seriestripp, manuell hämtning av saknade seriestrippar samt några mindre
  gränssnittsförbättringar och felrättningar.

* {{ page.major }}
  **[MusicPiped](https://f-droid.org/packages/deep.ryd.rydplayer/)**
  [uppdaterades](https://github.com/deep-gaurav/MusicPiped/releases) från
  0.2.3-beta till 1.0.2 och har skrivits om helt i Flutter med ett helt
  omarbetat gränssnitt och ny funktionalitet.

* **Mastalab** heter numera
  **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)** och
  har fått en ny logotyp! Den här
  [uppdateringen](https://gitlab.com/tom79/mastalab/tags) från 1.70.0 till
  1.72.0 lägger till stöd för GNU Social, en uppdelad aviseringstidslinje,
  möjlighet att visa allt innehåll bakom innehållsvarningarna i en tråd med
  ett tryck, en uppladdningsknapp för PeerTube, en snabbknapp som låter
  Pleromas administratörer och moderatorer ta bort inlägg samt några mindre
  förbättringar och felrättningar.

* **[Fennec
  F-Droid](https://f-droid.org/packages/org.mozilla.fennec_fdroid/)**
  [uppdaterades](https://www.mozilla.org/en-US/firefox/android/notes/) från
  64.0.2 till 65.0 med bättre prestanda, stöd för bildformatet
  [WebP](https://developers.google.com/speed/webp/) och förbättrad säkerhet
  genom starkare skydd mot stacköverskrivning. Dessutom en ny ikon. (Ändrad
  av Mozilla, inte av oss.)

### Betauppdateringar

Följande uppdateringar föreslås inte automatiskt om du inte har aktiverat
”Instabila uppdateringar” i F-Droid-appens inställningar, men du kan fälla
ut fliken ”Versioner” och installera dem manuellt. De är märkta som beta av
en anledning. Fortsätt på egen risk.

* **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)**
  [uppdaterades](https://github.com/vector-im/riot-android/blob/HEAD/CHANGES.rst)
  från 0.8.21 till 0.8.22. Observera att versionen inte släpptes på Play
  Butik och bör betraktas som en betaversion. Den har ett irriterande
  visningsfel på Android 4.x. Versionen ger ett helt nytt gränssnitt för
  säkerhetskopiering och återställning av nycklar, uppdaterade teman och en
  ny ikon, stöd för delad skärm, autofokus vid fotografering, omorganiserade
  aviseringsinställningar och många felrättningar.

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
