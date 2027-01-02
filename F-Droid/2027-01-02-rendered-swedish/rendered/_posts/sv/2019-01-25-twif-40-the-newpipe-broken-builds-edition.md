---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 40
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 20
number_of_beta_updated_apps: 1
number_of_downgraded_apps: 1
number_of_removed_apps: 2
number_of_updated_apps: 71
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 40: Upplagan om NewPipe och trasiga byggen'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om NewPipe och trasiga byggen samt om att vi har
fler än 5 000 följare på Mastodon. Det finns **{{ page.number_of_added_apps
}}** nya och **{{ page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

Hej allihop, här kommer ett nytt TWIF-nummer! Stort tack till
**[@Licaon\_Kter](https://forum.f-droid.org/u/Licaon_Kter)** som skrev
[nummer 38]({% post_url 2019-01-12-twif-38 %})! Tyvärr hade vi problem med
att uppdatera webbplatsen, vilket gjorde att det blev nästan två veckor
försenat. Nu har vi en tillfällig lösning för snabbare uppdateringar och
arbetar på en permanent. Det här numret täcker både TWIF 39 och 40.

### NewPipe och trasiga byggen

Vi har haft problem med att bygga de flesta appar och i synnerhet
**[NewPipe](https://f-droid.org/packages/org.schabi.newpipe/)**.
**[@Bubu](https://forum.f-droid.org/u/Bubu)** rapporterar:

1. Google ändrar några saker i YouTubes webbgränssnitt → NewPipe kan inte
   längre spela upp YouTube-videor (den förra versionen fungerar dock).
2. NewPipe-teamet släpper snart en uppdatering som rättar problemet.
3. F-Droids byggserver är inte helt stabil just nu, så byggen körs bara
   ungefär vartannat dygn.
4. Det första bygget av NewPipe misslyckas på grund av ett internt serverfel
   hos GitHub. Härligt!
5. Nu skickar Google på något sätt ut en licensändring till Android
   SDK-förråden med vissa tillägg om
   [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation).
   Eftersom SDK-verktygen kontrollerar licensens hashvärde programmatiskt
   slår detta ut alla CI-flöden som installerar Android SDK-komponenter. Det
   slår också ut de flesta byggen i F-Droid, däribland nästa bygge av
   NewPipe. Härligt igen!
6. Jag försöker lista ut vad vi behöver ändra i våra skript för att
   konfigurera byggservern så att det fungerar igen. Lösningar som andra
   projekt har hittat fungerar tydligen inte för oss, eftersom vi måste
   använda en äldre revision av sdk-tools.
7. Efter nästan en dag av misslyckade försök att bygga om F-Droids
   byggservrar börjar allt mirakulöst fungera igen utan att vi har ändrat
   något. (Tog Google tillbaka sin ändring?) Arbetet följdes
   [här](https://gitlab.com/fdroid/fdroidserver/issues/620) och
   [här](https://gitlab.com/fdroid/fdroidserver/merge_requests/610).

Lärdomar:

* Allt går sönder vid sämsta tänkbara tillfälle.
* NewPipe behöver en snabbare uppdateringskanal än F-Droids
  huvudförråd. Diskussionen finns
  [här](https://github.com/TeamNewPipe/NewPipe/issues/1981).
* Vi behöver spegla sdkmanager-förrådet så att Google inte kan slå ut hela
  vår infrastruktur på distans.

Den långsiktiga lösningen är att [bygga Android SDK som fri
programvara](https://forum.f-droid.org/t/call-for-help-making-free-software-builds-of-the-android-sdk/4685),
så att vi blir helt fria från Google och deras begränsande licensvillkor. Om
du är lika frustrerad över detta som vi är, titta gärna i
[forumtråden](https://forum.f-droid.org/t/call-for-help-making-free-software-builds-of-the-android-sdk/4685)
och se om du kan hjälpa till! **--@Coffee**

### Över 5 000 följare på Mastodon

Vi passerade 5 000 följare på Mastodon den här månaden. Vi är glada att allt
fler hittar oss och att Mastodon fortsätter att växa.

### Appar som nedgraderats

* Version 2.1 av spelet
  **[2048](https://f-droid.org/packages/com.uberspot.a2048/)** fungerade
  inte och har tagits bort från förrådet. Version 2.2 väntas snart.

### Nya appar

Våra volontärer har arbetat flitigt med att lägga till nya appar, totalt {{
page.number_of_added_apps }}!

* **[YidKey KD](https://f-droid.org/packages/click.dummer.yidkey/)**:
  Jiddisch-tangentbord (kompatibilitetsdekomponering).
* **[Diceware Password
  Generator](https://f-droid.org/packages/com.aptasystems.dicewarepasswordgenerator/)**:
  Skapa Diceware-lösenord.
* **[Librery](https://f-droid.org/packages/com.example.harisont.librery/)**:
  Hantera dina e-böcker.
* **[NextCompanion](https://f-droid.org/packages/com.example.hochi.nextcompanion/)**:
  Fristående, inofficiell klient för nextbike.
* **[File
  Manager](https://f-droid.org/packages/com.github.axet.filemanager/)**:
  Filhanterare med stöd för att bläddra med rootbehörighet.
* **[Turtl](https://f-droid.org/packages/com.lyonbros.turtl/)**: Ett säkert,
  krypterat alternativ till Evernote.
* **[M-Droid](https://f-droid.org/packages/com.mdroid/)**: Inofficiell
  F-Droid-klient med Material Design.
* **[Simple Decred
  Widget](https://f-droid.org/packages/com.simpledecredwidget/)**: Widget
  som visar växelkursen för Decred.
* **[NorthDog Audio
  Compass](https://f-droid.org/packages/cz.harvie.northdog/)**: Ljudkompass
  i 3D.
* **[House of
  Cards](https://f-droid.org/packages/eu.veldsoft.house.of.cards/)**:
  Kortspel som liknar patiens.
* **[Lona](https://f-droid.org/packages/io.github.lufte.lona/)**: Ett
  ormliknande HTML5-spel.
* **[App
  Lock](https://f-droid.org/packages/io.github.subhamtyagi.privacyapplock/)**:
  Lås appar för att skydda din integritet.
* **[HgLauncher](https://f-droid.org/packages/mono.hg/)**: Ett startprogram
  för en lugn dag.
* **[TpmsMonitor](https://f-droid.org/packages/nodomain.freeyourgadget.tpmsmonitor/)**:
  Hantera däcktryckssensorer via Bluetooth.
* **[Flyve MDM
  Agent](https://f-droid.org/packages/org.flyve.mdm.agent.mqtt/)**: Hantera
  och säkra dina mobila enheter och appar effektivt.
* **[FASTer App Search
  Tool](https://f-droid.org/packages/org.ligi.faster/)**: Hitta appar genom
  att skriva.
* **[Presence
  Publisher](https://f-droid.org/packages/org.ostrya.presencepublisher/)**:
  Publicera regelbundet till ett MQTT-ämne.
* **[Tape
  Measure](https://f-droid.org/packages/org.secuso.privacyfriendlytapemeasure/)**:
  Gör om din enhet till ett måttband eller en linjal.
* **[News](https://f-droid.org/packages/press.condense.www/)**: Ett system
  för nyhetsrekommendationer med parametrar som användaren kan anpassa.
* **[Pixel
  Artist](https://f-droid.org/packages/rodrigodavy.com.github.pixelartist/)**:
  Skapa pixelkonst på Android.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* Det fanns ett
  [fel](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/issues/288) i
  underhållsutgåvan 4.9.1a av
  **[Telegram](https://f-droid.org/packages/org.telegram.messenger/)** som
  gjorde att inga meddelanden synkroniserades för vissa användare. Vi har
  tagit bort versionen från F-Droid. För dem som redan har uppdaterat finns
  nu källkoden till version 5.2 publicerad i ursprungsprojektet. Vi väntar
  oss att den versionen snart kommer till F-Droid.

* Några betydande ändringar i
  **[Rocket.Chat](https://f-droid.org/packages/chat.rocket.android/)** 3.2.0
  med en ny användarvy och en ny rumsvy, stöd för att rummet är tystat,
  möjlighet att ta bort kontot och att ta ett foto och skicka det direkt
  samt flera andra förbättringar.

* Flera månaders utveckling ligger bakom
  **[Waistline](https://f-droid.org/packages/com.waist.line/)**, en app för
  att följa kalorier och vikt, som
  [uppdaterades](https://github.com/davidhealey/waistline/releases) från
  2.3.7 till 2.4.2. Det finns för många ändringar för att lista alla, men
  här är ett urval. Matfiltret har förenklats, det går att filtrera efter
  land och en ny gemensam sida för livsmedel, måltider och recept ersätter
  de separata sidorna. Det finns mycket mer.

* **[SecScanQR](https://f-droid.org/packages/de.t_dankworth.secscanqr/)**
  [uppdaterades](https://github.com/Fr4gorSoftware/SecScanQR/releases) från
  1.1.9 till 1.2.0 med sökmotorn Startpage, en bekräftelsedialog innan
  historiken raderas och runda startikoner. En säkerhetsrättning hindrar
  operativsystemet från att ta skärmbilder, och behörigheten ”WRITE EXTERNAL
  STORAGE” behövs nu bara när du vill spara den skapade QR-koden.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.64.1 till
  1.65.1 med stöd för att ta bort PeerTube-videor, att hantera
  NSFW-markeringar för PeerTube-videor och många felrättningar.

* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)**
  [uppdaterades](https://gitlab.com/gdroid/gdroidclient/tags) från 0.6.2
  till 0.7.1 med en ny listvy, liknande appar ordnade efter likhet,
  möjlighet att dra nedåt för att uppdatera, olika sorteringssätt, förslag
  på appar du kanske också gillar, en avinstalleringsknapp och flera andra
  förbättringar och felrättningar.

* **[Sugarizer](https://f-droid.org/packages/org.olpc_france.sugarizer/)**
  är en implementation av [Sugar Learning Platform](https://sugarlabs.org),
  en plattform för barns lärande. I den här
  [uppdateringen](https://github.com/llaske/sugarizer/blob/HEAD/CHANGELOG.md)
  till 1.1.0 tillkom aktiviteterna Ebook Reader, Exerciser och Sprint Math
  samt en sorteringspalett i Journal. Nu går det att hantera flera objekt i
  Journal, kopiera från Journal till enheten och tvärtom, visa en
  introduktion till hjälpen på startskärmen och visa hjälp för aktiviteter i
  listvyn. Utgåvan innehåller också många felrättningar.

* {{ page.major }} **[OONI
  Probe](https://f-droid.org/packages/org.openobservatory.ooniprobe/)**
  släppte version 2.0.0 med ett grundligt omarbetat gränssnitt. OONI Probe
  är ett verktyg för att mäta internetcensur och andra former av
  störningar. Det kan bidra till att upptäcka sådant som [det
  här](https://ooni.torproject.org/post/zimbabwe-protests-social-media-blocking-2019/).
  Bland höjdpunkterna i
  [uppdateringen](https://github.com/ooni/probe-android/releases) finns en
  översiktsvy för alla testresultat, förbättrad webbplatstestning där du kan
  välja webbplats och visning av dataanvändning per test.

### Betauppdateringar

Följande uppdateringar föreslås inte automatiskt om du inte har aktiverat
”Instabila uppdateringar” i F-Droid-appens inställningar, men du kan fälla
ut fliken ”Versioner” och installera dem manuellt. De är märkta som beta av
en anledning. Fortsätt på egen risk.

* **[F-Droid Privileged
  Extension](https://f-droid.org/packages/org.fdroid.fdroid.privileged/)**
  uppdaterades från 0.2.8 till 0.2.9

### Borttagna appar

* **[Mathdroid](https://f-droid.org/wiki/page/org.jessies.mathdroid)**
* **[33C3 Schedule](https://f-droid.org/wiki/page/org.ligi.fahrplan)**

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
