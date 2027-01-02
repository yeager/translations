---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 26
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:matrix.org](https://matrix.to/#/#fdroid:matrix.org)'
number_of_updated_apps: 79
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 26 – Tagesschaus F-Droid-förråd och förbättrat översättningsflöde'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret driver Tagesschau ett F-Droid-förråd, arbetet med att förbättra översättningarna börjar och automatiseringen av byggservern slutförs. Dessutom finns 2 nya och {{ page.number_of_updated_apps }} uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Tagesschau driver ett eget F-Droid-förråd

Vi fick nyligen veta att
[Tagesschau](https://en.wikipedia.org/wiki/Tagesschau_(German_TV_series))
distribuerar sin officiella app via ett eget F-Droid-förråd på
`https://service.tagesschau.de/app/repo`.

Vi ser det som ett stort steg framåt för användarnas rättigheter och
frihet. Tyvärr är appen inte [fri programvara med öppen
källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), trots
att den finansieras med offentliga medel. Om pengarna är offentliga bör även
[koden vara offentlig](https://publiccode.eu).

För icke-tyskspråkiga läsare kan nämnas att Tagesschau är Tysklands
nationella tv-nyheter och sänds varje dag kl. 20.00. För en längre och mer
nyanserad beskrivning, [se
Wikipedia](https://en.wikipedia.org/wiki/Tagesschau_(German_TV_series)).

#### Arbetet med att förbättra översättningarna i Weblate börjar

**[@\_hc](https://forum.f-droid.org/u/hans)** och **[@uniq](https://chaos.social/@uniq)** ska tillsammans förbättra arbetsflödet i Weblate som en del av en finansierad satsning. Arbetet är särskilt inriktat på Markdown, som vi använder på den här webbplatsen. Vi ska också arbeta med översättningar för appbutiker, som [Fastlane](https://fastlane.tools) och [Triple-T](https://github.com/Triple-T). Dessutom finns lite tid för att stabilisera [Jekyll](https://jekyllrb.com) så att det kan stödja fler än nio språk på vår webbplats. Om du är Ruby-utvecklare och vill hjälpa till med det senare, [hör gärna av dig]({{ site.baseurl }}/about/#contact).

#### Automatisering av byggservern

**[@uniq](https://chaos.social/@uniq)** har lagt sista handen vid sin automatisering av byggservern med viss hjälp från **[@\_hc](https://forum.f-droid.org/u/hans)**. Samma [Ansible](https://en.wikipedia.org/wiki/Ansible_%28software%29)-konfiguration kan också användas för [verifieringsservrar](https://reproducible-builds.org).

#### Nya appar

* **[Adaptive Brightness
  Tile](https://f-droid.org/packages/com.rascarlo.adaptive.brightness.tile/)**:
  Snabbinställningsruta för adaptiv ljusstyrka.
* **[BookmarkOS](https://f-droid.org/packages/com.weskenyon.bookmarkos/)**:
  Appen låter dig dela webbadresser direkt från Android-webbläsare till
  BookmarkOS.

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.featured }} Visste du att appar numera kan spåra var du är och vad
  du tittar på med hjälp av högfrekventa ljud som människor inte kan höra?
  Appar med viss spårningsprogramvara fångar via telefonens mikrofon upp
  toner från tv-, radio- och webbannonser, men också från reklamskyltar,
  butiker och idrottsarenor. Se till exempel [den här artikeln i SC
  Magazine](https://www.scmagazineuk.com/invasive-apps-track-ultrasonic-sounds-via-mobile-microphone/article/1474717).

  Då kommer **[PilferShush Jammer](https://f-droid.org/packages/cityfreqs.com.pilfershushjammer/)** in i bilden, med både passiv och aktiv mikrofonstörning. I sitt huvudsakliga läge håller appen mikrofonen exklusivt låst så att andra appar inte ens kan öppna den. Om det inte fungerar, eller om du misstänker att systemappar är inblandade, finns också ett aktivt störningsläge som sänder egna toner från telefonens högtalare. Förhoppningen är att de stör spårningsljuden. Det är förstås mindre tillförlitligt, och ännu bättre är att från början undvika att installera fientliga appar med sluten källkod.

  Den här veckan uppdaterades PilferShush Jammer från 2.0.13 till 2.2.2. Appen kan nu granska andra appar, lista deras möjligheter och visa vilka som innehåller SDK:t för NUHF-beacons. Den kan också granska en enskild app och bland annat visa om den använder mikrofonen. Slutligen finns en ny aviseringskanal och flera andra mindre förbättringar och felrättningar.

* **[Yalp
  Store](https://f-droid.org/packages/com.github.yeriomin.yalpstore/)**
  uppdaterades från 0.43 till 0.45-legacy med stöd för flera konton, korrekt
  hantering av uppdelade APK-filer och en rad andra förbättringar och
  felrättningar.

* **[PocketMaps](https://f-droid.org/packages/com.junjunguo.pocketmaps/)**
  är en kartvisare med navigering. Uppdateringen från 2.3 till 2.6 visar nu
  uppackningen i statusfältet, ger ett nytt alternativ för att öppna kartan
  vid varje start, har ett hjälpalternativ i huvudmenyn som länkar till
  dokumentationen på nätet och rättar flera krascher.

* **[MatLog
  Libre](https://f-droid.org/packages/com.pluscubed.matloglibre/)** visar
  Androids systemlogg ”logcat” med löpande uppdatering, därav det lite
  skojiga namnet. I version 1.2.0 rättades widgeten för Android 8 och
  senare. Dessutom tillkom en inställning för att filtrera taggar, en
  förloppsindikator vid filinläsning och stöd för att dela kärnloggen i
  ZIP-filer. Bland andra små förbättringar finns också rättningar av flera
  krascher.

* {{ page.major }} ”Simple mobile tools”-apparna **[File
  Manager](https://f-droid.org/packages/com.simplemobiletools.filemanager/)**
  och
  **[Flashlight](https://f-droid.org/packages/com.simplemobiletools.flashlight/)**
  uppdaterades till 5.0.1 respektive 5.0.0. Lägsta Android-version höjdes
  från 4.1 till 5.0 och G+-knappen ersattes med en Reddit-knapp, utöver
  några mindre rättningar.

* {{ page.major }} **[Open Link
  With](https://f-droid.org/packages/com.tasomaniac.openwith.floss/)**
  uppdaterades från 1.9-floss till 2.3-floss. Appen låter dig öppna en länk
  i en annan Android-app när du har fastnat i webbläsaren. Nu kan du låta
  appen föreslå alla webbläsare som tidigare, bara en viss webbläsare eller
  inga webbläsare alls. Flera efterfrågade avancerade inställningar har
  också lagts till. Du kan dessutom ange OLW självt som webbläsare, så att
  alla länkklick automatiskt går via OLW och du slipper använda ”dela länk”.

* **[Password Store](https://f-droid.org/packages/com.zeapo.pwdstore/)**
  lagrar lösenord i enkla textfiler som krypteras med OpenPGP. Uppdateringen
  till 1.3.1 ger en ny adaptiv ikon, möjlighet att installera på ett externt
  [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital), en annan
  sorteringsordning för lösenord, visning av HOTP-kod om den finns, säker
  lösenordsinmatning och andra felrättningar och mindre förbättringar.

* **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  uppdaterades från 2.3.2+fcr till 2.3.4+fcr med uppdaterade översättningar
  och rättningar av anslutningsproblem med JID av typen user@ip och av
  sändning av OMEMO-krypterade filer till ChatSecure-användare på iOS.

* {{ page.featured }} Återigen stora uppdateringar av
  **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**! Den
  här veckan gick appen från 1.15.2 till 1.17.1 med följande nyheter:
  - **Fullständigt stöd för
    [PeerTube](https://en.wikipedia.org/wiki/PeerTube)**: Kommentera, följ,
    dela, svara och favoritmarkera från ditt eget Mastodon-konto!
  - Ny layout för PeerTube-instanser
  - Ny videospelare som gör PeerTube kompatibelt med alla enheter
  - Fullständig intern omarbetning av liveuppdateringar, som nu använder
    WebSockets med wss i strömningsadressen
  - Möjlighet att tillåta liveuppdateringar bara när appen körs
  - Röd ram runt medier som saknar beskrivning när du skriver ett inlägg
  - Flera mindre förbättringar och felrättningar

* **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)** och
  **[miniVector](https://f-droid.org/packages/com.lavadip.miniVector/)**
  uppdaterades båda från 0.8.15 till 0.8.18. Riot är en
  [Matrix](https://matrix.org)-klient för chatt, gruppchatt och röst- och
  videosamtal med valfri end-to-end-kryptering. miniVector är en resurssnål
  avgrening av Riot som saknar några tunga beroenden och behöver färre
  behörigheter, men saknar stöd för röst- och videosamtal. Ändringarna
  omfattar förbättrade dialogrutor, videomeddelanden och
  förhandsgranskningsvyn, ett nytt Status.im-tema och stöd för ”lazy
  loading”. Den sistnämnda stora interna ändringen minskar starttiden samt
  minnes- och dataförbrukningen. Funktionen betraktas fortfarande som
  instabil och måste aktiveras via en ”labs”-inställning.

* **[Syncopoli](https://f-droid.org/packages/org.amoradi.syncopoli/)** är en
  rsync-klient för telefonen, för närvarande bara från telefonen till
  fjärrmålet. Version v0.5 ger möjlighet att lägga till flera källkataloger
  och verifiera SSH-värdens fingeravtryck, korrekt hantering av mellanslag
  och strängar i rsync-alternativ, export av den globala konfigurationen
  till konfigurationsfilen och rättningar av skrivfel och krascher.

* **[Blokada v3
  (annonsblockerare)](https://f-droid.org/packages/org.blokada.alarm/)**
  uppdaterades från 3.4.100500 till 3.6.101401 med bättre allmän
  tunnelstabilitet, lägre dataförbrukning, en ny vy för avancerade
  inställningar, ett alternativ för att hindra systemet från att stoppa
  Blokada vid strömsparläge, ett alternativ för att bara uppdatera listor
  via wifi samt flera andra mindre förbättringar och många felrättningar.

* **[The Light](https://f-droid.org/packages/org.hlwd.bible/)** har bibeln
  på flera språk. Version 3.4 är en mindre underhållsversion som lägger till
  13 artiklar och 7 Youtube-profiler.

* **[Emerald
  Launcher](https://f-droid.org/packages/ru.henridellal.emerald/)** är ett
  lättviktigt, anpassningsbart startprogram som stöder ikonpaket och har
  många inställningar för sin storlek. Den här veckan uppdaterades det från
  0.5.6.2 till 0.6.0.2 med genvägar, helskärmsläge, alternativet ”Visa
  tangentbordet vid start”, kategoriväxling med volymknapparna, förbättrat
  tema för handledningen, val av en egen ikon från enhetens lagring och
  flera rättningar.

* **[Manyverse](https://f-droid.org/packages/se.manyver/)** uppdaterades
  från 0.18.10-02.beta till 0.1810.16-beta och låter dig nu redigera
  profilbilden. Den första synkroniseringen går minst fem gånger så snabbt.

* **[AnySoftKeyboard](https://f-droid.org/packages/com.menny.android.anysoftkeyboard/)**
  uppdaterades från 1.9.2055 till 1.9.2445 med följande ändringar:
  - Förbättringar av strömsparläget. Du kan välja vilka funktioner som ska
    ingå i det.
  - Det går också att välja ett mörkt, enkelt tema i strömsparläget. Detta
    är frivilligt.
  - Ny Workman-layout och rättningar för den gemensamma översta tangentraden
    i terminalläget och för långa knapptryck. Arbetet gjordes av Alex
    Griffin.
  - Uppdaterade översättningar: AR, BE, EU, FR, HU, IT, KA, KN, KU, LT, NB,
    NL, PT, RO, RU, SC, UK.
  - Rättning av för liten text för ordförslag på vissa enheter

#### Betauppdateringar

Även följande app uppdaterades, men visas bara som uppgraderingsbar om du
aktiverar ”Instabila uppdateringar” i F-Droids inställningar:

* **[ownCloud](https://f-droid.org/packages/com.owncloud.android/)**
  uppdaterades från 2.9.0-beta.1 till 2.9.0-beta.2

#### Tips och synpunkter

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
