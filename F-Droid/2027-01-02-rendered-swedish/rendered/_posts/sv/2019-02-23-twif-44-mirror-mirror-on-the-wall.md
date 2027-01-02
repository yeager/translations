---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 44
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
number_of_updated_apps: 35
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 44: Spegel, spegel på väggen'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om arbetet med speglar i F-Droid 1.6 alpha 1, en
ny blogg på Planet F-Droid, underhåll av förslagskön och den tryckta fjärde
delen av Izzys F-Droid-serie. Det finns **{{ page.number_of_added_apps }}**
nya och **{{ page.number_of_updated_apps }}** uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Arbete med speglar i F-Droid 1.6 alpha 1

**[@\_hc](https://forum.f-droid.org/u/hans)** har ägnat större delen av veckan åt stödet för speglar i F-Droid. Allt arbetet finns med i nästa alfautgåva av F-Droid 1.6, alpha 1. Ett antal mindre relaterade fel har rättats, och nu väljs en slumpmässig spegel för varje APK-hämtning.

För själva indexet används fortfarande den gamla modellen för
reservväxling. Den börjar alltid med F-Droids huvudförråd och går bara över
till en spegel om det misslyckas. Vi behöver fundera mer på detta eftersom
försök som **[@\_hc](https://forum.f-droid.org/u/hans)** gjort med
slumpmässigt val av spegel för indexet visar att det orsakar många onödiga
indexhämtningar.

Till sist, viktiga ändringar är på gång! Testa gärna 1.6-alpha1!

### Ny blogg på Planet F-Droid

**[@vanitasvitae](https://gitlab.com/vanitasvitae)** lade till [Handy News Reader](https://handynewsreader.blogspot.com/) på [Planet F-Droid](https://fdroid.gitlab.io/planet/). Eftersom bloggens flöde också innehåller inlägg på tyska och polska letar han efter ett sätt att filtrera bort dem.

### Underhåll av förslagskön

När **[@Izzy](https://forum.f-droid.org/u/izzy)** var klar med rensningen i
[rfp](https://gitlab.com/fdroid/rfp) och
[fdroiddata](https://gitlab.com/fdroid/fdroiddata) gick han över till
löpande underhåll. Han håller nu jämna steg med nya ärenden och ser till att
arbetet går framåt. Ganska många appar är redo att paketeras och väntar på
att någon ska ta sig an dem.

Om du har undrat varför så många nya appar fortsätter att läggas till i
F-Droid är det alltså därför!

### Fjärde delen av Izzys F-Droid-serie publicerad i tryck

Den fjärde delen av F-Droid-serien av
**[@Izzy](https://forum.f-droid.org/u/izzy)** publicerades i tidningen
**c’t**. Den motsvarar del tre av bloggserien, som bör finnas på nätet om
ungefär en vecka.

### Nya appar

* **[AusweisApp2](https://f-droid.org/packages/com.governikus.ausweisapp2/)**:
  Använd det elektroniska id-kortet med mobilen.
* **[Indigenous](https://f-droid.org/packages/com.indieweb.indigenous/)**:
  Klient för IndieWebs Micropub och Microsub.
* **[Money Manager
  Ex](https://f-droid.org/packages/com.money.manager.ex/)**: Hantera pengar
  och följ utgifter.
* **[Binary
  Eye](https://f-droid.org/packages/de.markusfisch.android.binaryeye/)**:
  Ytterligare en streckkodsläsare.
* **[LDAP
  Sync](https://f-droid.org/packages/de.wikilab.android.ldapsync/)**:
  Synkronisera dina kontakter med LDAP.
* **[Chord
  Reader](https://f-droid.org/packages/org.handmadeideas.chordreader/)**:
  Sök efter, visa, transponera och spara ackord på telefonen.
* **[Crazyflie
  Client](https://f-droid.org/packages/se.bitcraze.crazyfliecontrol2/)**:
  Styr din Crazyflie-quadcopter från mobilen.

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* **[DuckDuckGo Privacy
  Browser](https://f-droid.org/packages/com.duckduckgo.mobile.android/)**
  [uppdaterades](https://github.com/duckduckgo/Android/releases) från 5.15.1
  till 5.18.0. Uppdateringen rättar ett fel som gjorde att det inte gick att
  öppna länkar på startskärmen eller länkar som delats, lägger till en
  informationsruta som visar hur sökwidgeten installeras och förbättrar
  datarensningen. Webbadressfältet har också putsats och fått några mindre
  felrättningar.

* **[EteSync](https://f-droid.org/packages/com.etesync.syncadapter/)** 1.2.0
  [finns nu](https://github.com/etesync/android/blob/HEAD/ChangeLog.md) med
  en knapp för att installera OpenTasks om det saknas och en varning när
  händelseinbjudningar skickas till klienter som inte stöder e-postbilagor.

* **[PianOli](https://f-droid.org/packages/com.nicobrailo.pianoli/)** är ett
  spel för småbarn med ett litet piano. Den här
  [uppdateringen](https://github.com/nicolasbrailo/PianOli/releases) från
  1.1 till 1.4 ger ett nytt barnlås som hindrar att appen stängs av
  misstag. Nu bör det vara lite svårare för små barn att stänga appen, och
  tyvärr också för vuxna. Ett varningsljud när appen avslutas är också nytt.

* **[FairEmail](https://f-droid.org/packages/eu.faircode.email/)**
  [uppdaterades](https://github.com/M66B/open-source-email/releases) från
  1.333 till 1.338 med förbättrad automatisk länkning, bättre val av bilagor
  som infogas i meddelandet, synkronisering på begäran, stöd för
  halvautomatisk kryptering och en meny för att skjuta upp meddelandet i den
  utökade meddelandevyn.

* **[Shelter](https://f-droid.org/packages/net.typeblog.shelter/)**
  [uppdaterades](https://git.angry.im/PeterCxy/Shelter/releases) till 1.4
  med genvägar för ”länkad upptining”, en funktion som förmedlar
  kameraåtkomst, stöd för widgetar över profilgränser, stöd för att visa och
  hantera alla installerade appar (vilket kan få saker att sluta fungera)
  och en global sökning i appen.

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
