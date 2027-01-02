---
author: Coffee
authorWebsite: https://forum.f-droid.org/u/coffee
layout: post
title: 'Den här veckan i F-Droid, vecka 20'
---

[F-Droid](https://f-droid.org/) är ett
[förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar
med öppen
källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en
[klient](https://f-droid.org/packages/org.fdroid.fdroid/) för att komma åt
det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att
skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt för fri
programvara som utvecklas av många bidragsgivare. Här är deras berättelse
från den gångna veckan.

#### F-Droids kärna

* [Rudloff](https://social.rudloff.pro/profile/rudloff) har varit mycket
  aktiv igen och står för merparten av de tolv nya apparna, ett rekord!

* [_hc](https://forum.f-droid.org/u/hans) har taggat och släppt
  [fdroidserver]({{ site.baseurl
  }}/docs/Installing_the_Server_and_Repo_Tools/) v1.0.4. Den här versionen
  rättar äntligen problemen som nämndes [för två veckor sedan]({{
  site.baseurl }}/2018/05/04/this-week-in-fdroid-w18.html). Om användarna av
  ditt förråd klagar på att de [inte kan
  uppdatera](https://forum.f-droid.org/t/unable-to-get-apps-and-update-f-droid),
  uppdatera så snart som möjligt!

  Bakom kulisserna kan fdroidserver nu utföra de flesta uppgifter utan Android SDK och förlitar sig i stället på [androguard](https://pypi.org/project/androguard/).

* [_hc](https://forum.f-droid.org/u/hans) lade också till en
  säkerhetsskanner för Python i byggprocessen. Den hittade inget, men är
  ändå bra att ha trots att bygget tar 1,5 minut längre.

* [hotlittlewhitedog](https://forum.f-droid.org/u/hotlittlewhitedog) har
  arbetat med att få F-Droid-klienten att fungera på Android TV.

#### Nyheter från gemenskapen

* [hellcp](https://forum.f-droid.org/u/hellcp) skickade in [en
  ikon](https://forum.f-droid.org/t/new-icon-for-fennec-f-droid/2810/3) till
  vår ikonutmaning för Fennec, och den ser riktigt bra ut! Diskussionen är
  livlig, så [delta gärna](https://forum.f-droid.org/t/2810) eller [skicka
  in en annan ikon](https://forum.f-droid.org/t/2810)!

#### Nya appar

* [JustChess](https://f-droid.org/packages/com.alaskalinuxuser.justchess/):
  Schack för en eller två spelare
* [Om](https://f-droid.org/packages/com.enjoyingfoss.om/): Meditera med
  närvaro för att öka din emotionella intelligens
* [Torchlight](https://f-droid.org/packages/com.fake.android.torchlight/):
  Använd kamerablixten som ficklampa
* [arXiv Papers](https://f-droid.org/packages/com.rockbyte.arxiv/): Sök
  efter, hämta och spara vetenskapliga artiklar från arXiv
* [Password
  Hash](https://f-droid.org/packages/com.uploadedlobster.PwdHash/): Skapa
  lösenord för varje webbplats
* [FragDenStaat](https://f-droid.org/packages/de.fragdenstaat.app/):
  Navigera i FragDenStaat
* [sesam](https://f-droid.org/packages/de.larcado.sesam/): Hashbaserad
  lösenordshanterare
* [Router Keygen
  YoloSec](https://f-droid.org/packages/net.yolosec.routerkeygen2/):
  Generera standardsäkerhetsnycklar för WPA/WEP
* [LeMonde.fr](https://f-droid.org/packages/org.mbach.lemonde/): Läser
  RSS-flödet från LeMonde.fr och hämtar artiklar i appen
* [SeaMapDroid](https://f-droid.org/packages/org.seamapdroid/): Bläddra i
  OpenSeaMap på telefonen
* [Pain
  Diary](https://f-droid.org/packages/org.secuso.privacyfriendlypaindiary/):
  Vill du följa och dela information om din smärta? Med det här programmet
  kan du göra det privat.
* [Episodie](https://f-droid.org/packages/pl.hypeapp.episodie/): Upptäck och
  följ sändningstider för tv-serier

#### Uppdaterade appar

Totalt uppdaterades 68 appar den här veckan. Här är höjdpunkterna:

* [Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)
  uppdaterades från 1.8.8 till 1.9.0 och _sparar_ nu faktiskt dina
  profiländringar :D. Problemet med att hemflödet frös har rättats, och
  viktigast av allt finns nu både ett mörkt tema _och_ ett kompakt läge!

* [Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)
  [1.8.0](https://github.com/tuskyapp/Tusky/releases/tag/v1.8.0) nådde
  F-Droid med bättre aviseringar för Android 7 och senare (Nougat). Länkar
  till inlägg och profiler öppnas nu i appen, sökningen hittar även inlägg,
  och mycket annat har ändrats.

* [Vespucci](https://f-droid.org/packages/de.blau.android/) uppdaterades
  från 10.1.2-fdroid till 10.2.4.0 och kan nu vid behov använda
  positionsleverantörer av typen ”network”. Den hanterar också
  omdirigeringar från http till https och TLS 1.2 för äldre
  Android-versioner samt innehåller flera mindre ändringar och
  felrättningar. Vespucci bör dessutom uppdateras automatiskt i F-Droid
  framöver.

* [Delta Chat](https://f-droid.org/packages/com.b44t.messenger/) fick en
  större uppdatering från 0.16.0 till 0.17.2, med [en mängd
  ändringar](https://github.com/deltachat/deltachat-android/blob/HEAD/CHANGELOG.md#v0170).

* [OctoDroid](https://f-droid.org/packages/com.gh4a/) är nu på
  4.3.2. Stjärnmarkerade förråd flyttades till bokmärkesvyn och några
  irriterande kraschfel rättades.

* Simple Mobile Tools
  ([Calculator](https://f-droid.org/packages/com.simplemobiletools.calculator/),
  [Calendar](https://f-droid.org/packages/com.simplemobiletools.calendar/),
  [Camera](https://f-droid.org/packages/com.simplemobiletools.camera/),
  [Contacts](https://f-droid.org/packages/com.simplemobiletools.contacts/),
  [Draw](https://f-droid.org/packages/com.simplemobiletools.draw/), [File
  Manager](https://f-droid.org/packages/com.simplemobiletools.filemanager/)
  och
  [Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/))
  fick alla ett större versionslyft till 4.0.x. Gemensamt för apparna är att
  appikonerna fått en skugga i Material-stil och att du nu kan anpassa
  startprogrammets färg under `Settings -> Customize colors`.

#### Borttagna appar
* [RunnerUp](https://f-droid.org/packages/org.runnerup/) togs bort helt
  eftersom den både är beroende av och innehåller det ofria ANT+-SDK:t.

#### I nästa TWIF

Vad som hamnar i nästa TWIF är helt upp till dig! Det finns alldeles för
många appuppdateringar för att vi ska kunna hålla reda på alla, så vi
behöver din hjälp med att lyfta fram de intressantaste ändringarna. Vi hör
förstås gärna också om allt annat som på något sätt rör F-Droid.

Berätta gärna i [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på forumet
eller tagga ditt inlägg med [#fdroid](https://floss.social/tags/fdroid) på
Mastodon. (Nämn även
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) så att det säkert
når vår instans.) Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

Synpunkter? Prata med oss i #fdroid på [Freenode](https://freenode.net/), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade. Du kan också delta i diskussionen på
[forumet](https://forum.f-droid.org/), [skriva på
Mastodon](https://floss.social/@fdroidorg) eller, om du absolut måste,
[twittra till oss](https://twitter.com/fdroidorg).
