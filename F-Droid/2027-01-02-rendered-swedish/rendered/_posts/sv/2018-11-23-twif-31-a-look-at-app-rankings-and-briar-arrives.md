---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 31
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 16
number_of_updated_apps: 58
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 31: En titt på rangordning av appar och Briar kommer till F-Droid'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret tittar vi närmare på apprankningar och Briar kommer som reproducerbart bygge.
Det finns **{{ page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}** uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### En titt på rangordning av appar

**Mobilsicher** undersökte hur olika appbutiker rangordnar sina appar i sökresultaten. F-Droid nämndes som ett alternativ som medvetet använder en mycket enkel algoritm för rangordning, även om den inte är särskilt effektiv. [Artikel på tyska](https://mobilsicher.de/hintergrund/kritisch-hinterfragt-app-rankings-auf-android-und-ios).

#### Nya appar

* **[Image SMS](https://f-droid.org/packages/click.dummer.imagesms/)**:
  Skicka mycket små bilder med långa textmeddelanden utan MMS eller
  internet.

* **[The Kana
  Quiz](https://f-droid.org/packages/com.noprestige.kanaquiz/)**: En enkel
  app för att öva på att känna igen japanska tecken.

* Pro-versionerna av **Simple Mobile Tools** hittar nu till F-Droid:
  **[Simple Contacts
  Pro](https://f-droid.org/packages/com.simplemobiletools.contacts.pro/)**,
  **[Simple File Manager
  Pro](https://f-droid.org/packages/com.simplemobiletools.filemanager.pro/)**,
  **[Simple Gallery
  Pro](https://f-droid.org/packages/com.simplemobiletools.gallery.pro/)**
  och **[Simple Notes
  Pro](https://f-droid.org/packages/com.simplemobiletools.notes.pro/)**. Se
  [den här
  forumtråden](https://forum.f-droid.org/t/simple-mobile-tool-are-becoming-paid/4553)
  för bakgrunden.

* **[KindMind](https://f-droid.org/packages/com.sunyata.kindmind/)**:
  Uppmärksamma känslor av sorg och otillfredsställda behov.

* **[Quoting
  Stars](https://f-droid.org/packages/de.fzi.bettyrieckmann.quotingstars/)**:
  App för tyst kommunikation 2017.

* **[Wave Lines
  Wallpaper](https://f-droid.org/packages/de.markusfisch.android.wavelines/)**:
  Vågig bakgrundsbild.

* **[Quicksy](https://f-droid.org/packages/im.quicksy.client/)**: En
  avknoppning av den populära Jabber/XMPP-klienten
  [Conversations](https://f-droid.org/packages/eu.siacs.conversations/) från
  samma utvecklare. Den lägger till automatisk kontaktupptäckt. Registrera
  dig med ditt telefonnummer så föreslår Quicksy automatiskt möjliga
  kontakter utifrån telefonnumren i den lokala adressboken. Det löser
  problemet med en tom kontaktlista för den som skapar ett nytt
  XMPP-konto. Till skillnad från andra meddelandeappar som använder
  telefonnummer bevarar Quicksy XMPP:s federerade natur.

* **[Aruba Networks
  Login](https://f-droid.org/packages/io.mkg20001.arubanetworkslogin/)**

* **[Acastus
  Photon](https://f-droid.org/packages/name.gdr.acastus_photon/)**:
  Onlinesökning efter adresser och intressanta platser för navigeringsappar.

* {{ page.featured }}
  **[Briar](https://f-droid.org/packages/org.briarproject.briar.android/)**
  har äntligen kommit! Det är en meddelandeapp och ett socialt nätverk som
  inte är beroende av internet, men kan använda det när det finns, och som
  utbyter meddelanden direkt mellan telefoner. På så sätt liknar den
  **[Manyverse](https://f-droid.org/packages/se.manyver/)**. Tack vare att
  **[@Tovok7](https://blog.grobox.de)** satte upp
  [disorderfs](https://salsa.debian.org/reproducible-builds/disorderfs) kan
  Briar nu byggas [reproducerbart](https://reproducible-builds.org), vilket
  upphovspersonen kräver för att vi ska få publicera den.

* **[XScreenSaver](https://f-droid.org/packages/org.jwz.xscreensaver/)**:
  Den välkända samlingen skärmsläckare som följer med de flesta Linux- och
  Unix-system finns nu även i din mobil!

* **[OpenTopoMap
  Viewer](https://f-droid.org/packages/org.nitri.opentopo/)**: Kartvisare
  för OpenTopoMap med import av GPX-filer.

* **[UserLAnd](https://f-droid.org/packages/tech.ula/)**: Det enklaste
  sättet att köra GNU/Linux-distributioner på Android utan rootbehörighet.

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.major }} **[MinCal
  Widget](https://f-droid.org/packages/cat.mvmike.minimalcalendarwidget/)**
  uppdaterades från 0.4.0 till 1.0.0 med hänvisning till ”tekniska
  förbättringar”. Nu krävs minst Android 8.0, ett _enormt_ kliv från 4.4.

* {{ page.major }} En stor uppdatering för **[Scarlet
  FDroid](https://f-droid.org/packages/com.bijoysingh.quicknote/)**, den
  funktionsrika anteckningsappen som tidigare hette **Material
  Notes**. Uppdateringen från 4.5.4 till 5.9.7 ger förbättrad sökning med
  färgade taggar, bättre export med stöd för Markdown, många nya funktioner
  och ett nytt gränssnitt för anteckningsalternativ och alla menyer.

* **[Music Player
  GO](https://f-droid.org/packages/com.iven.musicplayergo/)** är en
  resurssnål musikspelare med ett färgglatt och enkelt ”Unified UI”. Den
  uppdaterades från 3.1.3.2 till 3.4.2 med finjusterat gränssnitt, en ram
  runt det valda albumet, ändrade teman, ett sökfält med mera.

* **[aRevelation](https://f-droid.org/packages/de.igloffstein.maik.aRevelation/)**,
  en lösenordshanterare, uppdaterades till 1.9 med en rättning för Nokia 8
  och andra mindre felrättningar.

* **[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/)**
  uppdaterades från 3.37.2 till 3.40.3 med många ändringar. Nu går det att
  markera flera objekt i sökvyn, lagring av IP-adresser kräver aktivt
  medgivande, säkerheten har stärkts och innehåll som klistras in i e-post-
  och signaturredigerarna rensas. Dessutom finns många ändringar och
  rättningar av gränssnittet och användarupplevelsen.

* En uppmärksammad uppdatering även för
  **[oandbackup](https://f-droid.org/packages/dk.jens.backup/)**, från
  0.2.13 (som släpptes i mars i år) till 0.3.4-universal. Den lägger till
  ett program skrivet i Rust för uppgifter som kräver rootbehörighet, samt
  andra förbättringar av byggprocessen.

* **[Open
  Contacts](https://f-droid.org/packages/opencontacts.open.com.opencontacts/)**,
  den säkra kontaktlistan, släppte 7.0 med en kraschfix för LineageOS,
  hjälptext för nummerpresentation, en rättning för aviseringar om missade
  samtal och alternativet ”Nyheter” i huvudmenyn.

* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)**, en
  alternativ klient för F-Droids förråd, uppdaterades från 0.1.4 till
  0.2.1. Uppdateringen rättar layouten på mycket små och mycket stora
  skärmar samt uppdateringsknappen för installerade appar. Den ger också en
  animering för bildinläsning, två nya huvudvyer och andra
  gränssnittsförbättringar och rättningar.

* **[The Light](https://f-droid.org/packages/org.hlwd.bible/)**, en bibelapp
  med flera språk, uppdaterades till 3.6 med stöd för Android 8.0. Widgeten
  kommer att anpassas till Android 8.0 senare och är tills vidare avstängd.

* **[AtmosphereLogger](https://f-droid.org/packages/org.tamanegi.atmosphere/)**
  loggar lufttryck med enhetens barometer. Efter två år fick den nytt liv
  och gick från 0.1.4 till 0.2.3. Tyvärr publiceras inga ändringsloggar, men
  appen verkar åtminstone ha fått en exportfunktion.

* **[Transistor](https://f-droid.org/packages/org.y20k.transistor/)**, en
  enkel app för internetradio, släppte 3.1.0 med en ny appikon, bättre
  hantering av länkar från radio-browser.info, ett nytt färgschema och flera
  felrättningar.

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
