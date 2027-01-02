---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 49
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 7
number_of_beta_updated_apps: 1
number_of_downgraded_apps: 0
number_of_removed_apps: 0
number_of_updated_apps: 76
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 49: Upplagan om AnySoftKeyboard och Transdroid Torrent Search'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om blandat arbete med F-Droid och uppdateringar
av AnySoftKeyboard och Transdroid Torrent Search. Det finns **{{
page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}**
uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Arbete med F-Droid

**[@\_hc](https://forum.f-droid.org/u/hans)** arbetade med F-Droid-klienten den här veckan och har skapat en versionstagg för 1.6-alpha2. Den innehåller några stora användbarhetsförbättringar och bättre kodkvalitet, vilket gör vissa svårbegripliga delar av koden mycket lättare att förstå. Den bör nå förrådet snart, om den inte redan finns där när du läser detta.

På annat håll börjar översättningsarbetet med Weblate ge resultat genom att
förenkla arbetsflödet för webbplatsens översättningar, och synkroniseringen
är snart redo att köras av vem som helst.

**[@nicoalt](https://forum.f-droid.org/u/nicoalt)** arbetade med att [inkludera den senaste versionen av fdroidserver i Repomaker](https://gitlab.com/fdroid/repomaker/merge_requests/215), vilket just nu är det sista hindret för en utgåva. Då hittade han ett [fel](https://gitlab.com/fdroid/fdroidserver/merge_requests/636) och väntar nu på att andra ska ge återkoppling och slå samman rättningen.

### Nya appar

* **[Working Time
  Alert](https://f-droid.org/packages/com.androidfromfrankfurt.workingtimealert/)**:
  Missa aldrig tiden då det är dags att gå hem.
* **[Aegis](https://f-droid.org/packages/com.beemdevelopment.aegis/)**
* **[HeaterRC](https://f-droid.org/packages/com.dynamite.heaterrc/)**:
  Fjärrstyr värmaren via sms.
* **[Ghost Commander - SFTP
  plugin](https://f-droid.org/packages/com.ghostsq.commander.sftp/)**: Kom
  åt filer via SFTP.
* **[VirtualXposed](https://f-droid.org/packages/io.va.exposed/)**: Använd
  Xposed utan att ha root-behörighet, låsa upp starthanteraren eller ändra
  systemavbildningen.
* **[Aard 2](https://f-droid.org/packages/itkach.aard2/)**: Ordbok för
  offlinebruk.
* **[Firefox Lite](https://f-droid.org/packages/org.mozilla.rocket/)**:
  Snabb och lättviktig webbläsare.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[EteSync](https://f-droid.org/packages/com.etesync.syncadapter/)**
  [uppdaterades](https://github.com/etesync/android/blob/HEAD/ChangeLog.md)
  till 1.4.0. Även de första förberedelserna inför synkronisering görs nu i
  delar, vilket bör hjälpa vid mycket stora synkroniseringar.

* **[Cythara](https://f-droid.org/packages/com.github.cythara/)** 3.1
  [lägger till](https://github.com/gstraube/cythara/releases) stämning av
  altfiol.

* {{ page.featured }}
  **[AnySoftKeyboard](https://f-droid.org/packages/com.menny.android.anysoftkeyboard/)**
  [uppdaterades](https://github.com/AnySoftKeyboard/AnySoftKeyboard/releases)
  till 1.10.364 med adaptiva färger som automatiskt anpassar tangentbordets
  färger efter den aktuella appen. Nytt är också nattläget, som växlar
  tangentbordet och appen till ett mörkt tema. Dessutom finns
  energibesparande justeringar, en uppdaterad byggprocess som ger en mindre
  binärfil, tangentbordslayouten Halmak för engelska samt sedvanliga
  översättningsuppdateringar och felrättningar.

* **[Simple Calendar
  Pro](https://f-droid.org/packages/com.simplemobiletools.calendar.pro/)**
  [uppdaterades](https://github.com/SimpleMobileTools/Simple-Calendar/blob/HEAD/CHANGELOG.md)
  från 6.3.2 till 6.4.1 med e-postpåminnelser och förbättrad synkronisering
  av CalDAV-händelser i bakgrunden.

* **[OpenUntis](https://f-droid.org/packages/de.perflyst.untis/)** är en
  alternativ Android-klient med fri källkod för schemaläggningssystemet
  Untis. [Uppdateringen](https://github.com/Perflyst/OpenUntis/releases)
  till 2.2.0 gör nu telefonen ljudlös när en lektion börjar och flyttar
  fokus till inloggningsknappen efter skanning av QR-koden eller
  återställning från inställningarna.

* **[DarkCroc
  Theme](https://f-droid.org/packages/de.spiritcroc.darkcroc.substratum/)**
  [uppdaterades](https://github.com/SpiritCroc/DarkCroc-Android-theme/releases)
  till 1.4 med ett alternativ för rundade hörn. Alternativet för aggressiv
  ändring av systemets tema togs bort.

* **[Fedilab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.76.0 till
  1.77.1 med stöd för omröstningar på Mastodon, en inställning för att ta
  bort bilden när en webbadress delas och en inställning för att dölja
  knappen ”Ta bort” i aviseringar.

* **[ClipboardCleaner](https://f-droid.org/packages/io.github.deweyreed.clipboardcleaner/)**
  [uppdaterades](https://github.com/DeweyReed/ClipboardCleaner/releases)
  till 1.3.0 med ett alternativ för att ställa in tjänstens tidsgräns och en
  hjälpikon som förklarar varför appen kanske inte fungerar.

* **[DroidShows](https://f-droid.org/packages/nl.asymmetrics.droidshows/)**
  är en nystart för DroidSeries Offline TV Shows Tracker med många
  extrafunktioner och ett förbättrat gränssnitt. Efter ett uppehåll på
  nästan ett och ett halvt år har en ny
  [uppdatering](https://github.com/ltGuillaume/DroidShows/releases) kommit
  till version 7.8.0. Den ger fullgott stöd för Android Pie. Nu kan du ändra
  språket för sammanfattningen per serie och ange mappen för dagliga
  säkerhetskopieringar via knappen Säkerhetskopiering. Dessutom finns
  diverse mindre förbättringar av gränssnittet och användarupplevelsen samt
  rättningar.

* **[Telegram](https://f-droid.org/packages/org.telegram.messenger/)**
  [uppdaterades](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/blob/HEAD/Changelog.md)
  till 5.4.0 med automatisk videouppspelning, nya inställningar för
  automatisk mediehämtning och alternativ för utloggning. Uppdateringen
  innehåller också rättningar för OpenStreetMap och ett alternativ för att
  växla mellan tre servrar för kartplattor.

* {{ page.major }} **[Transdroid Torrent
  Search](https://f-droid.org/packages/org.transdroid.search/)**
  [uppdaterades](https://github.com/erickok/transdroid-search/releases) från
  3.12 till 4.0. Uppdateringen höjer lägsta Android-version till 4.0 och
  lägger till stöd för egna RSS-sökflöden.

* **[VLC](https://f-droid.org/packages/org.videolan.vlc/)** tog ett stort
  kliv genom flera
  [uppdateringar](https://code.videolan.org/videolan/vlc-android/blob/HEAD/NEWS)
  från 3.0.13 till 3.1.0 och kräver nu minst Android 4.2. Bland nyheterna
  finns en introduktionsvy för nya användare, A–B-upprepning, manuell
  låsning av orienteringen i videospelaren, möjlighet att gruppera videor
  efter mapp och kompakta ljudlistor på små skärmar.

* **[Simple sms
  remote](https://f-droid.org/packages/tranquvis.simplesmsremote/)** låter
  dig fjärrstyra en telefon via
  sms.
  [Uppdateringen](https://github.com/tranquvis/SimpleSmsRemote/releases)
  till 1.3.0 innehåller en ny modul för ljudinspelning, en ny logotyp och
  förbättrade aviseringar.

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
