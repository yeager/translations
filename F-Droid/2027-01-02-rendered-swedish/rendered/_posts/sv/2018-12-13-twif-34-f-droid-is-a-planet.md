---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 34
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 3
number_of_updated_apps: 59
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 34: F-Droid är en planet'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret berättar vi om den nya Planet F-Droid, efterlyser bidrag
till den och presenterar den första artikeln i Izzys F-Droid-serie på
engelska. Det finns **{{ page.number_of_added_apps }}** nya och **{{
page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Planet F-Droid finns nu

F-Droid har nu [en egen planet](https://fdroid.gitlab.io/planet/) tack vare
det hårda arbete som **[@vanitasvitae](https://gitlab.com/vanitasvitae)**
lagt ned på att på egen hand sätta upp den! En så kallad planet samlar
blogginlägg från medlemmar i gemenskapen (se till exempel
[http://planet.fsfe.org](http://planet.fsfe.org) eller
[https://planet.jabber.org](https://planet.jabber.org)). Om du i hemlighet
har följt arbetet via
[forumet](https://forum.f-droid.org/t/planet-f-droid-org-feed-aggregator-for-android-dev-related-blogs/4481)
kan du nu också hitta [Gregor Santners blogg](https://gsantner.net/) på
Planet F-Droid. Han är känd för
**[Markor](https://f-droid.org/packages/net.gsantner.markor/)**,
**[MemeTastic](https://f-droid.org/packages/io.github.gsantner.memetastic/)**
och
**[dandelion\\*](https://f-droid.org/packages/com.github.dfa.diaspora_android/)**.

### Upprop om bidrag till Planet F-Droid

Hej alla entusiaster och projektledare inom fri programvara och Android!
Vill du att din blogg om fri programvara med öppen källkod och Android ska
ingå i [Planet F-Droid](https://fdroid.gitlab.io/planet/)? Läs Planet
F-Droids [regler för att lägga till
bloggar](https://gitlab.com/fdroid/planet/wikis/inclusion-rules) eller [läs
mer om den](https://gitlab.com/fdroid/planet/wikis/Planet-F-Droid).

### Första artikeln i Izzys F-Droid-serie finns på engelska

**[@Izzy](https://forum.f-droid.org/u/izzy)** [skriver](https://mastodon.technology/users/IzzyOnDroid/statuses/101210904206926714)

Jag har just publicerat den första artikeln i min F-Droid-serie. ”F-Droid:
The privacy-friendly alternative to Google Play Store” finns på
[https://android.izzysoft.de/articles/named/fdroid-intro-1](https://android.izzysoft.de/articles/named/fdroid-intro-1).

Den tyska artikeln finns nu också på samma ställe.

![Skärmbild av artikeln]({% asset
posts/2018-12-13-twif-34-f-droid-is-a-planet/izzy_ct_fdroid_article_part_1.jpg
%})

### Nya appar

* **[DeltaCamera](https://f-droid.org/packages/de.uwepost.android.deltacam/)**:
  Registrera rörelser (förändringar) i en enda bild.
* **[AnLinux](https://f-droid.org/packages/exa.lnx.a/)**: Kör Linux på
  Android utan rootbehörighet med hjälp av
  **[Termux](https://f-droid.org/packages/com.termux/)** och
  **[RoMote](https://f-droid.org/packages/wseemann.media.romote/)**. Flera
  distributioner och kombinationer av fönsterhanterare och skrivbordsmiljöer
  finns tillgängliga.
* **[/d/gapps](https://f-droid.org/packages/org.droidtr.deletegapps/)**: Ta
  bort eller inaktivera Gapps.
* **[PeerTube](https://f-droid.org/packages/net.schueller.peertube/)** är en
  federerad plattform (ActivityPub) för videoströmning som använder P2P
  (WebTorrent) direkt i webbläsaren.
* **[DecSync CC](https://f-droid.org/packages/org.decsync.cc/)** och
  **[spaRSS
  DecSync](https://f-droid.org/packages/org.decsync.sparss.floss/)**
  använder [DecSync](https://github.com/39aldo39/DecSync)-biblioteken för
  att synkronisera nyckel–värdepar utan server. De hanterar kontakter och
  kalendrar respektive RSS. För att börja synkronisera behöver du bara
  synkronisera katalogen ”DecSync” i det primära externa lagringsutrymmet,
  till exempel med
  [Syncthing](https://f-droid.org/packages/com.nutomic.syncthingandroid/).
* **[NoSurf for
  reddit](https://f-droid.org/packages/com.aaronhalbert.nosurfforreddit/)**
  kallar sig ”världens första **icke-beroendeframkallande** Reddit-klient”
  och erbjuder sätt att begränsa tiden man slösar på Reddit.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[Music Player
  GO](https://f-droid.org/packages/com.iven.musicplayergo/)**
  [uppdaterades](https://github.com/enricocid/Music-Player-GO/releases) från
  3.5.0.2 till 3.5.2.1 med städad och förenklad kod, en ny funktion för att
  rulla genom att röra vid skärmkanten, mindre ändringar av gränssnitt och
  layout, en ny turkisk översättning, en mindre APK och diverse
  felrättningar.

* {{ page.featured }}
  **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.36.0 till
  1.39.0 och har nu en konsttidslinje! Knapparna för att dela vidare eller
  favoritmarkera är nu animerade, knappen för att skapa ett inlägg döljs när
  du rullar och det finns stöd för att schemalägga delningar av inlägg
  (inlägg kunde redan schemaläggas). Många fel har rättats. Allt ska nu
  också ha textbeskrivningar för synskadade användare.

* {{ page.featured }}
  **[Markor](https://f-droid.org/packages/net.gsantner.markor/)** har många
  ändringar i 1.5.0. Jag skulle kunna skriva en sammanfattning, men titta
  hellre på [blogginlägget om
  utgåvan](https://gsantner.net/blog/2018/12/09/markor-release-v1.5.html)
  som förklarar allt i bilder! (Och även i ord.)

* **[Open
  Contacts](https://f-droid.org/packages/opencontacts.open.com.opencontacts/)**
  [uppdaterades](https://gitlab.com/sultanahamer/OpenContacts/blob/HEAD/CHANGELOG)
  från 7.0 till 9.0 med ett mörkt tema, stöd för telefonnummer med symboler,
  möjlighet att ta bort alla kontakter, flera förbättringar av gränssnittet
  och användarupplevelsen samt felrättningar, däribland en viktig rättning
  av en krasch i Android 8 (Oreo). **Exportera och importera alla dina
  kontakter på nytt** för att sökningen ska fungera. Beklagar besväret, men
  det behövs bara en gång.

* **[AndStatus](https://f-droid.org/packages/org.andstatus.app/)**
  [uppdaterades](http://andstatus.org/changelog.html) till 45.01 med
  tidslinjen ”olästa aviseringar”. Hanteringen av HTML-innehåll har också
  förbättrats.

* **[SimpleEmail](https://f-droid.org/packages/org.dystopia.email/)** 1.3.0
  ger meddelandelistan en bättre layout, gör det möjligt att uppdatera
  listan och flyttar kontots färgväljare ut från de avancerade
  inställningarna.

* När vi ändå nämner SimpleEmail har appen som SimpleEmail bygger på,
  **[FairEmail](https://f-droid.org/packages/eu.faircode.email/)** under
  tiden fått mängder av uppdateringar och rättningar, alldeles för många för
  att lista här. Vi kan däremot nämna att appens systemkrav har sänkts så
  att den nu även fungerar med Android 5.

* På tal om e-post fick
  **[InboxPager](https://f-droid.org/packages/net.inbox.pager/)** en stor
  uppdatering till 4.0 med ett uppdaterat gränssnitt och en intern
  filhanterare.

* **[Conversations](https://f-droid.org/packages/eu.siacs.conversations/)**
  och **[Quicksy](https://f-droid.org/packages/im.quicksy.client/)** har
  sedan TWIF 26, då versionen var 2.3.4+fcr, löpande uppdaterats till
  nuvarande 2.3.9+fcr med felrättningar och små förbättringar:
  * Rättade fel med omnämnanden i gruppchattar när smeknamnet slutar med en
    punkt, behörighetsfrågor efter direktdelning, CVE-2018-18467 och
    omsändning av filer som inte skickats i gruppchattar, samt diverse fel
    för Android 9.
  * Förbättrad hantering av smeknamn i bokmärken, långt tryck på
    snabbmeddelandet ”tillåt” eller ”lägg till igen” visar ”avvisa”,
    PEP-avatarer gjordes offentliga för att fungera med den nya Prosody 0.11
    och stabiliteten i OMEMO förbättrades.
  * Lade till snabbmenyalternativ vid långt tryck på en avatar i en enskild
    chatt och ett menyval för att skicka ett privat meddelande i anonyma
    flerpartschattar (MUC).

* **[IceCatMobile](https://f-droid.org/packages/org.gnu.icecat/)**, en
  omprofilerad version av den senaste Firefox ESR-utgåvan med enbart fri
  programvara, har uppdaterats till version 60. Utöver de vanliga nyheterna
  går gränssnittet över till Photon och stödet för Android 4.0.4 och äldre
  upphör därmed. Om du använder Sync bör du hålla ett öga på [den här
  felrapporten](https://savannah.gnu.org/bugs/?50960) om funktionen
  plötsligt slutar fungera.

* **[Hacker's
  Keyboard](https://f-droid.org/packages/org.pocketworkstation.pckeyboard/)**
  har nu uppdaterats efter nästan två år utan uppdateringar. Inga omvälvande
  funktioner, främst rättningar och kompatibilitetsuppdateringar för nyare
  Android-versioner.

### Borttagna appar

* **[Iven News
  Reader](https://f-droid.org/wiki/page/com.iven.lfflfeedreader)** flyttades
  till arkivet eftersom upphovspersonen har markerat appen som föråldrad.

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
