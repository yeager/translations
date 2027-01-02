---
author: Blendergeek
edition: 28
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:matrix.org](https://matrix.to/#/#fdroid:matrix.org)'
number_of_updated_apps: 89
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 28 – upplagan om NewPipe och YouTube'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret har det inte hänt så mycket den här veckan, men vi har en hel del uppdaterade appar, bland annat den omtyckta YouTube-klienten NewPipe och även en app för att strömma musik från YouTube. Totalt finns 6 nya och {{ page.number_of_updated_apps }} uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.


#### Tillagda appar

* [MinCal
  Widget](https://f-droid.org/packages/cat.mvmike.minimalcalendarwidget/):
  Avskalad månadswidget
* [SauceNAO](https://f-droid.org/packages/com.luk.saucenao/): Inofficiell
  SauceNAO-klient
* [ForceDoze](https://f-droid.org/packages/com.suyashsrijan.forcedoze/):
  Aktivera Doze-läget direkt när skärmen släcks och stäng av
  rörelseavkänningen
* [baresip](https://f-droid.org/packages/com.tutpro.baresip/): SIP-klient
  för baresip
* {{ page.featured }} För alla som älskar att strömma musik från YouTube är
  [MusicPiped](https://f-droid.org/packages/deep.ryd.rydplayer/) rätt
  app. Med den kan du bläddra på YouTube och strömma musik direkt i ett rent
  gränssnitt i Material-stil.
* [Open
  Contacts](https://f-droid.org/packages/opencontacts.open.com.opencontacts/):
  Dölj kontakter för appar som stjäl dina kontaktuppgifter


#### Uppdaterade appar

* {{ page.major }}
  [Rocket.Chat](https://f-droid.org/packages/chat.rocket.android/) 3.0.0 kom
  till F-Droid den här veckan. Meddelanden lagras nu i en offlinedatabas så
  att användarna kan läsa dem utan nätverksanslutning. Stödet för emojier
  har förbättrats med bättre automatisk komplettering, och du kan nu reagera
  med egna emojier. Säkerheten har förbättrats genom en rättning av
  e-postbaserad tvåfaktorsautentisering. Andra nyheter är meddelandeutkast
  per kanal och möjlighet att fälla ihop och expandera textbilagor i
  meddelanden. Alla ändringar finns i
  [ändringsloggen](https://github.com/RocketChat/Rocket.Chat.Android/releases).
* [OpenLauncher](https://f-droid.org/packages/com.benny.openlauncher/) är
  ett alternativt startprogram för Android. Version 0.6.0 rättar några
  problem med gester och ger fler färginställningar samt bättre möjligheter
  att säkerhetskopiera och återställa inställningarna.
* Simple Mobile Tools fortsätter att bli bättre. Version 5.1.1 av
  [Calendar](https://f-droid.org/packages/com.simplemobiletools.calendar/)
  ger stöd för att dra ned för att uppdatera CalDAV-händelser samt bättre
  stöd för filter och färger. Som i alla 5.x-versioner av Simple Mobile
  Tools krävs nu minst Android 5.0.
* Utöver den höjda lägsta Android-versionen ger
  [Contacts](https://f-droid.org/packages/com.simplemobiletools.contacts/)
  5.1.0 ett valfritt fält för smeknamn, ett alternativ för att bara visa
  kontakter med telefonnummer, en rättning för försvunna kontakter och mer!
* [StreetComplete](https://f-droid.org/packages/de.westnordost.streetcomplete/)
  är en rolig och enkel app för att förbättra OpenStreetMap. Version 8.3 ger
  flera förbättringar av uppdrag om tillgänglighet och förbättrar formuläret
  för öppettider, utöver några andra förbättringar.
* [FairEmail](https://f-droid.org/packages/eu.faircode.email/) har
  utvecklats en del sedan 1.106. Flera säkerhetsfunktioner har lagts till,
  bland annat stöd för kryptering även av bilagor. En avancerad inställning
  låter också användare välja att upprätta osäkra anslutningar utan
  lösenord.
* [Fennec F-Droid](https://f-droid.org/packages/org.mozilla.fennec_fdroid/)
  är en ommärkt version av Mozilla Firefox för F-Droid. Version 63 kom till
  F-Droid den här veckan och riktar sig nu till Android Oreo. Nyheterna
  omfattar bild-i-bild för video, aviseringskanaler och språkvarianten
  kanadensisk engelska (en-CA).
* {{ page.featured }}
  [NewPipe](https://f-droid.org/packages/org.schabi.newpipe/) är en klient
  för den populära videowebbplatsen YouTube. Version 0.14.2 gav bättre
  layouter för surfplattor och en listvy för hämtade medier. Användare kan
  också enkelt dela prenumererade kanaler via menyn som öppnas när du håller
  ned ett objekt.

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
