---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 29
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
title: 'TWIF 29 – ny Matrix-server och vi söker spegeltestare'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret har vi många F-Droid-nyheter. Vi söker testare av speglar och hjälp med att utveckla en granskningsproxy. Vi sätter också upp en egen Matrix-server och har nyheter om Fairphone as a Service. På appsidan finns 12 nya och {{ page.number_of_updated_apps }} uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Vi söker testare av speglar

Vi har allt som behövs för att stödja speglar på plats och i drift. Nu
behöver vi bara användare som provar dem! Det här är fortfarande beta, så
rapportera gärna problem på
[forumet](https://forum.f-droid.org/t/call-for-testing-add-a-mirror-as-a-source-for-your-f-droid/4490)
eller i [ärendehanteraren för
admin](https://gitlab.com/fdroid/admin/issues). För att lägga till en spegel
skannar du QR-koden eller trycker på den från din Android-enhet och skickar
den till F-Droid. F-Droid frågar sedan om du vill lägga till den som spegel.

Här är speglarna:

&nbsp;&nbsp;&nbsp;<a href="https://fdroid.tetaneutral.net/fdroid/repo?fingerprint=43238D512C1E5EB2D6569F4A3AFBF5523418B82E0A3ED1552770ABB9A9C9CCAB">
![fdroid.tetaneutral.net]({% asset posts/2018-11-10-twif-29-new-matrix-server-and-mirror-testers-wanted/fdroid.tetaneutral.net.png %})</a>
&nbsp;&nbsp;&nbsp;<a href="https://mirror.cyberbits.eu/fdroid/repo?fingerprint=43238D512C1E5EB2D6569F4A3AFBF5523418B82E0A3ED1552770ABB9A9C9CCAB">
![mirror.cyberbits.eu]({% asset posts/2018-11-10-twif-29-new-matrix-server-and-mirror-testers-wanted/mirror.cyberbits.eu.png %})</a>
&nbsp;&nbsp;&nbsp;<a href="https://bubu1.eu/fdroid/repo?fingerprint=43238D512C1E5EB2D6569F4A3AFBF5523418B82E0A3ED1552770ABB9A9C9CCAB">
![bubu1.eu]({% asset posts/2018-11-10-twif-29-new-matrix-server-and-mirror-testers-wanted/bubu1.eu.png %})</a>

#### Vi söker hjälp med en granskningsproxy

**[@uniq](https://chaos.social/@uniq)** har satt samman en [granskningsproxy](https://gitlab.com/fdroid/fdroidserver/issues/418) som ser till att alla hämtningar under byggprocessen matchar en betrodd tillåtelselista. För att detta ska fungera tillförlitligt behöver den även kunna hantera HTTPS-hämtningar. Vi söker hjälp från personer med erfarenhet av MITMproxy eller liknande så att vi kan sätta samman en stabil och tillförlitlig konfiguration.

#### Timvisa uppdateringar av webbplatsens översättningar

Vi startade nyligen ett [projekt för att effektivisera
översättningsprocessen](https://forum.f-droid.org/t/calling-all-translators-new-project-to-streamline-translation-process/3877),
med särskilt fokus på webbplatsen och
Android-klienten. **[@\_hc](https://forum.f-droid.org/u/hans)**
[meddelade](https://forum.f-droid.org/t/calling-all-translators-new-project-to-streamline-translation-process/3877/38)
den första konkreta förbättringen av arbetsflödet. Nu byggs
[https://staging.f-droid.org](https://staging.f-droid.org) om varje
timme. Om du översätter webbplatsen kontrollerar byggprocessen alltså efter
uppdateringar en gång i timmen.

#### Fairphone as a Service (FaaS)

[Commown](https://commown.fr) (webbplatsen finns bara på franska) är ett
franskt kooperativ som stöder rättvis och hållbar elektronik genom att köpa
in och sedan hyra ut [Fairphone-telefoner](https://www.fairphone.com/en/)
till sina kunder. De meddelade nyligen att du nu kan välja mellan Fairphone
OS (Android med Googles appar) och Fairphone Open OS (AOSP utan proprietära
appar).

De förinstallerar flera appar i den öppna versionen (F-Droid, Fennec,
Silence, Amaze med flera) så att nybörjare får en bättre användarupplevelse
än med enbart AOSP:s föråldrade systemappar. Alla dessa appar installeras
från F-Droid så att de fortsätter att uppdateras av F-Droid-klienten.

Mer läsning

* [Commown hos Solar Impulse](https://solarimpulse.com/companies/commown)
* [Allmänningar som framtidens
  modell](https://medium.com/@myriamboure/commons-the-model-of-post-liberal-capitalism-55375f052a22)
  (Länk till Medium.com. Ursäkta igen.)

#### F-Droids Matrix-server

Flera av F-Droids kärnbidragsgivare använder Matrix för att kommunicera med
varandra och med F-Droids IRC-rum, som är sammankopplade med
Matrix. Allteftersom Matrix blivit populärare för detta har vi byggt upp vår
närvaro genom att skapa egna Matrix-rum i stället för dem som bryggan skapar
åt oss.

Vi har enats inom F-Droid om att nästa steg är att [sätta upp en egen
Matrix-server](https://gitlab.com/fdroid/admin/issues/94). Vi börjar i liten
skala och ger bara F-Droids kärnbidragsgivare tillgång, och då enbart till
F-Droids rum. **[@nicoalt](https://forum.f-droid.org/u/nicoalt)** och
**[Mathijs](https://forum.f-droid.org/u/mvgorcum)** har erbjudit sig att
administrera servern som oberoende
F-Droid-bidragsgivare. **[@\_hc](https://forum.f-droid.org/u/hans)** har
bidragit med en virtuell maskin för ändamålet, och installationen pågår nu.

Vi vill också tacka **Max Dor** för hans mycket generösa erbjudande att stå
värd för och administrera en komplett Matrix-installation för företagsbruk
som del av ett sponsoravtal med [Kamax](https://www.kamax.io). Vi valde dock
i det här skedet en minimal installation som vi kan sköta med egna resurser
och oberoende bidragsgivare.

#### Nya appar

* **[Keikai Launcher](https://f-droid.org/packages/com.anpmech.launcher/)**:
  Snabbt, minimalistiskt startprogram.
* **[Aria2App](https://f-droid.org/packages/com.gianlu.aria2app/)**
* **[Pretend You're
  Xyzzy](https://f-droid.org/packages/com.gianlu.pretendyourexyzzy/)**
* **[Share my
  number](https://f-droid.org/packages/com.github.characterdog.share_my_number/)**
* **[Gotify](https://f-droid.org/packages/com.github.gotify/)**: Klient för
  att ta emot pushaviseringar.
* **[Drowser](https://f-droid.org/packages/com.jarsilio.android.drowser/)**:
  Enkelt verktyg för att avsluta appar i bakgrunden.
* **[CineLog](https://f-droid.org/packages/com.ulicae.cinelog/)**: Spara
  filmrecensioner.
* **[aRevelation](https://f-droid.org/packages/de.igloffstein.maik.aRevelation/)**:
  Lösenordshanterare baserad på filformatet för lösenordshanteraren
  Revelation.
* **[Travel
  Mate](https://f-droid.org/packages/io.github.project_travel_mate/)**: En
  komplett reseguide.
* **[wX](https://f-droid.org/packages/joshuatee.wx/)**: Väderapp för
  stormjägare, meteorologer och väderentusiaster.
* **[YouTube
  Stream](https://f-droid.org/packages/org.thiolliere.youtubestream/)**:
  Hämta en YouTube-ström och öppna den i en lokal app.
* **[SuperFreezZ](https://f-droid.org/packages/superfreeze.tool.android/)**

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

På grund av tidsbrist utelämnades den här veckan appar utan webbadress till
ändringsloggen i sina F-Droid-metadata.

* **[Cythara](https://f-droid.org/packages/com.github.cythara/)** är en
  stämapparat för musikinstrument och uppdaterades från 2.8 till
  2.9. Uppdateringen lägger till stämning av cello, gör kromatisk stämning
  till standard och rättar ett rullningsproblem i liggande läge.

* **[Apple
  Flinger](https://f-droid.org/packages/com.gitlab.ardash.appleflinger.android/)**
  är ett roligt en- och flerspelarspel där man skjuter iväg äpplen med en
  slangbella. Uppdateringen från 1.5.3 till 1.5.5 lägger till 12
  vinterbanor, mer statistik på skärmen, en lista över översättare på
  eftertextskärmen och flera uppdaterade översättningar. Dessutom finns nu
  en wikisida på webbplatsen som beskriver hur man skapar nya banor.

* Är du trött på överlastade, ofria RSS-läsare som stjäl dina
  personuppgifter? Trött på krångliga synkroniseringsinställningar? Trött på
  att behöva skapa konton överallt? Prova
  **[Feeder](https://f-droid.org/packages/com.nononsenseapps.feeder/)**!
  Version 1.8.0 tar bort alternativet att synkronisera via surfzoner, rättar
  ett fel som hindrade automatisk synkronisering via mobilnätet, lägger till
  ett alternativ för att synkronisera när appen öppnas och förbättrar
  cachelagringen för att minska dataanvändningen och gör synkroniseringen
  snabbare. Den lägger också till en översättning till förenklad kinesiska
  och innehåller några mindre rättningar.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**, din
  fullfjädrade klient för Mastodon och PeerTube, uppdaterades till
  1.19.2. Uppdateringen lägger till möjligheten att blockera en domän från
  en profil och stöd för att dela vidare till den ursprungliga
  målgruppen. Det ljusa temat har gjorts om och temaväljaren har
  förbättrats. Dessutom finns flera mindre förbättringar av
  användarupplevelsen, ett arbete som fortfarande pågår, samt en mängd
  felrättningar.

* **[SolitaireCG](https://f-droid.org/packages/net.sourceforge.solitaire_cg/)**
  är en anpassning av Ken Magics ”Solitaire” för enheter med få fysiska
  knappar. I version 3.3 syns kortfärgen uppe till höger tydligare på de
  stora kortbilderna. Länkarna i hjälpfilerna har rättats och har nu länkar
  tillbaka till sidans början. Programmet byggs numera med Gradle i stället
  för Ant. Stort tack till Rudy Sudrich som gjorde den här utgåvan möjlig.

* **[Simpletask](https://f-droid.org/packages/nl.mpcjanssen.simpletask/)**
  uppdaterades från 10.2.7 till 10.2.9. Uppdateringen rättar en krasch när
  en uppgift markeras som slutförd eller återställs, tillståndet för
  kryssrutan när uppgiftslistan ändras och sorteringen av taggar.

* {{ page.featured }} **[Open
  Contacts](https://f-droid.org/packages/opencontacts.open.com.opencontacts/)**
  skyddar dina kontakter från appar som stjäl kontaktuppgifter genom att
  lagra dem i en separat databas. Appen kan bland annat visa personens namn
  när någon ringer. Version 5.0 gör posterna i samtalsloggen enhetligare
  genom att placera ikonerna på endera sidan, lägger till en hjälpvy och
  visar alla vyer i stående läge. Felet ”ogiltigt nummer” i
  telefonuppringaren visas nu direkt i vyn i stället för i en varningsruta.

* **[Tasks](https://f-droid.org/packages/org.tasks/)** uppdaterades från
  6.1.3 till 6.3.1 med en ny rad för plats i vyn för att redigera uppgifter,
  aviseringar när man lämnar en plats, möjlighet att ange slutförandegrad
  och status i CalDAV, en ny vit temafärg, nya ikoner, nya märken för listor
  och taggar samt många andra förbättringar av gränssnittet och
  användarupplevelsen. Lägsta Android-version höjdes också från 4.0.3 till
  4.1.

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
