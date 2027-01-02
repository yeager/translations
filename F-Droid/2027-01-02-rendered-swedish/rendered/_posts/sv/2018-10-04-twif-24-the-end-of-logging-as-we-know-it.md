---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 24
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
number_of_updated_apps: 25
title: 'TWIF 24 – slutet för loggningen som vi känner till den'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

Ett kort nummer den här veckan eftersom uppdateringsprocessen har suttit fast sedan i måndags. Vi berättar om nedläggningen av BotBot.me, 4 nya appar och {{ page.number_of_updated_apps }} uppdateringar, med en stor uppdatering av SnoopSnitch.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### BotBot.me stänger

Med hänvisning till de nya
[GDPR-reglerna](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)
och att utvecklingen stått still sedan 2015 kommer IRC-loggtjänsten
[BotBot.me](https://botbot.me) att [stänga den 5 november
2018](https://lincolnloop.com/blog/saying-goodbye-botbotme/) efter sex års
drift. BotBot.me loggar våra offentliga IRC-kanaler
[#fdroid](https://botbot.me/freenode/fdroid/) och
[#fdroid-dev](https://botbot.me/freenode/fdroid-dev/). Vi funderar just nu
på vad vi ska göra med de gamla loggarna och vad vi eventuellt ska ersätta
tjänsten med.

#### Nya appar

* **[Nomad](https://f-droid.org/packages/com.dfa.hubzilla_android/)**:
  Inofficiell klient för det distribuerade sociala nätverket Hubzilla
* **[X11-Basic](https://f-droid.org/packages/net.sourceforge.x11basic/)**:
  X11-Basic är en variant av programspråket BASIC med grafikstöd. Det har en
  rik uppsättning kommandon men är ändå lätt att lära sig.
* **[Disroot App](https://f-droid.org/packages/org.disroot.disrootapp/)**:
  En schweizisk armékniv för Disroot-plattformen
* **[AFReplacer](https://f-droid.org/packages/ru.ifproject.android.afr/)**:
  Byt urtavlor för Amazfit Bip i Mi Fit

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[Apple
  Flinger](https://f-droid.org/packages/com.gitlab.ardash.appleflinger.android/)**
  är ett spel inspirerat av Angry Birds. Version 1.5.0 lägger till
  prestationer och rättar ett fel i poängberäkningen.

* **[WaveUp](https://f-droid.org/packages/com.jarsilio.android.waveup/)**:
  Vinka över närhetssensorn för att väcka telefonen och slå på
  skärmen. Version 2.3.0 har en ny lista över ”undantagna appar”.

* {{ page.major }}
  **[SnoopSnitch](https://f-droid.org/packages/de.srlabs.snoopsnitch/)**
  uppdaterades från 1.0.3 till 2.0.7. SnoopSnitch är ett verktyg för att
  kontrollera säkerheten i mobilnät på kompatibla telefoner med
  rootåtkomst. Uppdateringen inför analys av Android-patchar och minskar
  batteriförbrukningen. Den innehåller också flera förbättringar av
  gränssnittet och användarupplevelsen, felrättningar och
  stabilitetsförbättringar.

* **[FairEmail](https://f-droid.org/packages/eu.faircode.email/)**
  uppdaterades från 0.69 till 0.71 och skickar nu ren text som
  alternativ. Verktyg, bibliotek och översättningar har uppdaterats,
  tillsammans med flera mindre förbättringar och felrättningar.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**,
  Mastodon-klienten, når version 1.13.6 på F-Droid. Konversationer kan nu
  öppnas från fjärrinstanser och förhandsgranskade medier visas i ett rutnät
  på 2 × 2. Problem med webbadresser, filter och aviseringar har åtgärdats
  och några krascher har rättats.

* **[Authorizer](https://f-droid.org/packages/net.tjado.passwdsafe/)**
  släpper sin första stabila version, 0.3.0, efter över ett års
  inaktivitet. Authorizer gör en gammal smarttelefon till en
  lösenordshanterare i hårdvara genom att emulera ett
  USB-tangentbord. Versionen kräver nu Android 5.0 i stället för 4.0 och
  lägger till en OTP-funktion, platshållare, asymmetriskt krypterad
  säkerhetskopiering, en integritetspolicy samt flera felrättningar och
  mindre ändringar.

#### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** och kom ihåg
att tagga med **[#TWIF](https://floss.social/tags/twif)**. Du kan också
använda [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tidpunkt för bidrag till nästa TWIF är **torsdag** kl. 12.00
UTC.

Allmänna synpunkter kan också skickas via Mastodon. Om du vill prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet](https://forum.f-droid.org/)**.
