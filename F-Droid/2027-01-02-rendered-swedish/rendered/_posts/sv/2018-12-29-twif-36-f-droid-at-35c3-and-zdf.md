---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 36
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 3
number_of_beta_updated_apps: 1
number_of_downgraded_apps: 0
number_of_removed_apps: 0
number_of_updated_apps: 90
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 36: F-Droid på 35C3 och ZDF'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om den andra delen av Izzys artikelserie, en
artikel om integritet hos ZDF, F-Droids deltagande på 35C3 och den nya
utgåvan F-Droid 1.5. Det finns **{{ page.number_of_added_apps }}** nya och
**{{ page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Andra delen av Izzys artikelserie om F-Droid finns nu

För alla som har väntat finns nu den andra delen av F-Droid-serien av
**[@Izzy](https://forum.f-droid.org/u/izzy)** på nätet: [F-Droid för
avancerade användare och
utvecklare](https://android.izzysoft.de/articles/named/fdroid-intro-2?lang=en).
(På engelska. Den tyska versionen kommer snart.)

### Artikel om F-Droid hos ZDF

[ZDF](https://www.zdf.de) publicerade en artikel på tyska som hjälper
läsarna att skydda sin integritet på Android genom att presentera F-Droid
och 10 av dess appar:
[https://www.zdf.de/nachrichten/heute/zehn-freundliche-android-apps-100.html](https://www.zdf.de/nachrichten/heute/zehn-freundliche-android-apps-100.html)

Torsten **[@Grote](https://blog.grobox.de)** intervjuades för
artikeln. Eftersom inte all information kom med i ZDF:s artiklar har han
publicerat [hela
utskriften](https://blog.grobox.de/2018/interview-zu-f-droid-mit-zdf-heute/)
på sin blogg.

Samtidigt påminner [Mike Kuketz](https://www.kuketz-blog.de)
[oss](https://social.tchncs.de/@kuketzblog/101289466745473597) om att även
om artikeln är trevlig så [finns ZDF:s medieapp bara i Play Butik och
fungerar inte alls utan Google
Play-tjänster](https://www.kuketz-blog.de/zdfmediathek-app-nutzung-nur-mit-google-play-diensten/).

(ZDF är Tysklands andra public service-kanal.)

### F-Droid på 35C3

Vi hade en fantastisk träff den första dagen av
[35C3](https://events.ccc.de/congress/2018/wiki/index.php/Main_Page).
Utvecklarna av **[K-9 Mail](https://f-droid.org/packages/com.fsck.k9/)**,
**[Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)**,
**[Offi](https://f-droid.org/packages/de.schildbach.oeffi/)**,
**[NewPipe](https://f-droid.org/packages/org.schabi.newpipe/)** och
**[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
var där, och troligen några till! Tack allihop för att ni kom.

* **[@\_hc](https://forum.f-droid.org/u/hans)** höll sitt föredrag om ”Wind”
  och [videon finns nu
  ute](https://media.ccc.de/v/35c3-9595-wind_off-grid_services_for_everyday_people).

* [Erik Albers](https://mastodon.social/@3rik) höll också ett föredrag som
  [presenterade F-Droid och 10 av dess bästa
  appar](https://pretalx.35c3oio.freifunk.space/35c3oio/talk/UFZYAS/).
  (Förmodligen inte samma som ZDF tog upp!)

### Nya appar

* **[Trime](https://f-droid.org/packages/com.osfans.trime/)**: Kinesisk
  inmatningsmetod med inmatningsmotorn Rime.
* **[OOS Firmware
  Extractor](https://f-droid.org/packages/fr.witchdoctors.c4ffein.oosfirmwareextractor/)**:
  Extrahera fast programvara från officiella OnePlus-ROM:ar.
* **[VLC](https://f-droid.org/packages/org.videolan.vlc/)**: Mediaspelaren
  VLC återvänder till huvudförrådet! VLC har varit mycket svårt att bygga,
  så även om vi ibland kunnat uppdatera det gick uppdateringarna direkt till
  arkivet. Nu anser vi att vi har tillräcklig kontroll över byggprocessen
  för att hålla det uppdaterat i huvudförrådet.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.fdroid }}
  **[F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/)** 1.5 [har
  släppts](https://gitlab.com/fdroid/fdroidclient/raw/HEAD/CHANGELOG.md)!
  Versionen ger förbättringar och felrättningar för ”Nearby Swap”,
  uppdaterade översättningar, stöd för utbyte via
  [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital), en översyn av
  användarupplevelsen och språket i appinformationen samt stöd för förråd
  som lagts till av ROM-utvecklare, originaltillverkare eller leverantörer
  via `additional_repos.xml`.

  Den här versionen föreslås ännu inte för automatisk installation, men om du kan stå ut med fel och vill hjälpa till att testa kan du öppna fliken ”Versioner” och installera den manuellt.

* **[DuckDuckGo Privacy
  Browser](https://f-droid.org/packages/com.duckduckgo.mobile.android/)**
  [uppdaterades](https://github.com/duckduckgo/Android/releases) från 5.13.0
  till 5.15.1 med möjlighet att göra en anonym enkät, nya inställningar för
  att automatiskt rensa flikar och data samt interna förbättringar av
  datarensningen.

* **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)** och
  **[miniVector](https://f-droid.org/packages/com.lavadip.miniVector/)**
  [uppdaterades](https://github.com/vector-im/riot-android/blob/HEAD/CHANGES.rst)
  från 0.8.18 till 0.8.20. Nu är behovsstyrd inläsning äntligen aktiverad
  som standard, vilket går snabbare och sparar minne. Dessutom finns
  fullständigt stöd för höger-till-vänster-text, möjlighet att beskära
  profilbilden innan den skickas och dölja statusområdet för att få mer
  plats på skärmen, bättre hantering av saknade parametrar i
  snedstreckskommandon, stöd för att ange meddelanden när någon sparkas ut
  eller stängs av, samtycke enligt
  [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation) i
  registreringen samt många mindre förbättringar och felrättningar.

* **[Nextcloud](https://f-droid.org/packages/com.nextcloud.client/)**
  [uppdaterades](https://github.com/nextcloud/android/blob/HEAD/CHANGELOG.md)
  till 3.4.1 med följande ändringar
  * Dölj nedladdningsalternativet när delningslänkar skapas
  * Redigera filer direkt med Collabora Server 4.0
  * Sortera raderade filer efter raderingsdatum som standard
  * Ange och redigera anteckningar på delade objekt
  * Sök i textfiler
  * Åtgärder för aviseringar
  * Kom ihåg senaste sökvägen vid uppladdning
  * Dela fil till ett Talk-rum
  * Visa lokal storlek i vyn ”På enheten”
  * Lägg till ett HTTP-huvud för SSO i begäran för Deck-appen
  * Diverse felrättningar

* **[Mysplash](https://f-droid.org/packages/com.wangdaye.mysplash/)**
  [uppdaterades](https://github.com/WangDaYeeeeee/Mysplash/releases) från
  3.4.1 till 3.4.5 med en nedladdningsapp, möjlighet att välja nedladdare,
  automatiskt nattläge samt diverse mindre ändringar och felrättningar.

* {{ page.featured }}
  **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  och **[Quicksy](https://f-droid.org/packages/im.quicksy.client/)**
  [uppdaterades](https://github.com/siacs/Conversations/blob/HEAD/CHANGELOG.md).
  Det är bara en korrigeringsutgåva sedan [TWIF 34]({% post_url
  2018-12-13-twif-34-f-droid-is-a-planet %}), men 2.3.10+fcr innehåller
  några trevliga förbättringar:
  * Synkronisera anslutning till och utträde ur gruppchattar mellan flera
    klienter
  * Rättade ett fel vid sändning av PGP-krypterade meddelanden från
    snabbsvar
  * Försök uppskatta startpositionen i ShareLocation utifrån SIM-kortet
  * Visa en varning i en kort meddelanderuta innan användaren går med i ett
    anonymt men inte privat rum, eftersom användarens JID kan bli offentligt
  * Visa en godkännandeknapp för att bekräfta en nedgradering av SASL, till
    exempel när servern har konfigurerats om

  …men den stora nyheten är att minimikravet för Android har sänkts till 4.1 tack vare arbetet av [Alex Palaistras](https://github.com/deuill). Tidigare var användare utan Android 4.4 eller senare och användare av Jolla- och BlackBerry-enheter med begränsad Android-kompatibilitet hänvisade till Conversations 1.23.8 eller tvungna att byta till **[Conversations Legacy](https://f-droid.org/packages/eu.siacs.conversations.legacy/)**. Nu kan de använda de senaste versionerna av Conversations och Quicksy. Läs dock hela [ändringsloggen](https://github.com/siacs/Conversations/blob/master/CHANGELOG.md) mellan 1.23.x och 2.3.10 så att du inte överraskas av ändringarna, som att svepning och OTR har tagits bort.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.41.2 till
  1.50.3:
  * Felet som fick tidslinjen att hoppa när man hämtade fler inlägg eller
    rullade nedåt hittades och rättades äntligen!
  * Nytt språk: norska
  * Bättre hantering av direktaviseringar
  * Gör det möjligt att snabbt växla mellan konton
  * Öppna profiler snabbare
  * Rätta ett fel som gjorde att anpassade fält saknades i vissa profiler
  * Diverse layoutförbättringar och felrättningar

  Samtidigt har 1.61 redan släppts och väntas snart i F-Droid, så håll utkik efter stöd för Pixelfed och helt anpassningsbara taggtidslinjer.

* **[KISS launcher](https://f-droid.org/packages/fr.neamar.kiss/)** är ett
  blixtsnabbt sökbaserat startprogram för appar, kontakter och
  inställningar. I den här
  [uppdateringen](https://github.com/Neamar/KISS/releases) från 3.5.2 till
  3.6.1 har systemet för att läsa in ikoner gjorts om och bör gå
  snabbare. Anpassade sökmotorer har också förbättrats något och
  alternativet att lägga till sms-avsändare i historiken har tagits bort för
  att följa Play Butiks policy.

* **[Fennec
  F-Droid](https://f-droid.org/packages/org.mozilla.fennec_fdroid/)**
  [uppdaterades](https://www.mozilla.org/en-US/firefox/android/notes/) till
  64.0.1 med snabbare och mer responsiv rullning. Prestandaproblem för
  användare med installerade lösenordshanterare har rättats, och
  förloppsindikatorn använder mindre processorkraft och energi. Filer som
  sparas i hämtningsmappen tas inte längre bort när Fennec
  avinstalleras. Filer som hämtades före uppdateringen kommer fortfarande
  att tas bort. Flytta dem till en annan mapp för att behålla dem.

* **[Transdroid](https://f-droid.org/packages/org.transdroid.full/)** är en
  hanterare för BitTorrent-klienter med stöd för populära klienter som
  µTorrent, Transmission, rTorrent och många fler. Den här
  [uppdateringen](https://github.com/erickok/transdroid/releases) från
  2.5.10 till 2.5.14 rättar filuppladdningar i Deluge-adaptern, flera
  krascher i specialfall och krascher i bakgrundstjänsten, samt många andra
  fel. Dessutom går appen åter att bygga på F-Droid. Den nedlagda
  streckkodsläsaren har tagits bort, stöd för okrypterad trafik utan TLS på
  Android 9 har lagts till, det går att ange plats i qBittorrent och
  storlekar i GB visas med två decimaler.

Det var allt för i år! Allt gott, så ses vi 2019!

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
