---
author: Coffee
authorWebsite: https://open.source.coffee
layout: post
title: 'TWIF 13 – kollektivtrafikupplagan'
---

Den här veckan i F-Droid 13, vecka 29, 2018

I det här numret har Öffi släppts som öppen källkod, Transportr 2.0 har
släppts, appbeskrivningarna har förbättrats och det irriterande felet som
får uppdateringar att ständigt dyka upp igen har rättats i den senaste
alfaversionen.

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

* [_hc](https://forum.f-droid.org/u/hans) finslipar fdroidserver för
  Ubuntu/bionic, men har framför allt arbetat med klientens inre delar och
  stängt omkring 40 ärenden. Version 1.3 närmar sig och ser ut att bli en
  bra, stabil version. Över 200
  [ärenden](https://gitlab.com/fdroid/fdroidclient/issues) återstår dock, så
  om du kan Android-utveckling är din hjälp mycket välkommen.

* [Izzy](https://forum.f-droid.org/u/izzy) har med hjälp av
  [_hc](https://forum.f-droid.org/u/hans) [lagt
  till](https://gitlab.com/fdroid/fdroidserver/merge_requests/529) den nya
  [antifunktionen
  NoSourceSince](https://monitor.f-droid.org/anti-feature/NoSourceSince),
  som automatiskt läggs till för alla appar med `NoSourceSince:` i
  metadata. Med andra ord blir det tydligare i klienten och på webbplatsen
  om källkoden till en app har försvunnit. Många appar har också uppdaterats
  på den här punkten, eller fått en beskrivning som anger att de inte längre
  underhålls.

  Den nya antifunktionen finns i 1.3-alpha4 om du vill testa den och kommer i 1.3 om du hellre väntar på den stabila versionen.

* Som redan antytts fortsatte [Izzy](https://forum.f-droid.org/u/izzy) att
  uppdatera appbeskrivningarna den här veckan. Ungefär var femte app kommer
  snart att ha en utförligare beskrivning. Ibland har även länkarna
  uppdaterats, till exempel när källkoden eller webbplatsen har
  flyttat. Arbetet är till 80 % klart och mer än 50 % har redan slagits
  samman med huvudgrenen.

* [Relan](https://forum.f-droid.org/u/relan) underhöll förrådets metadata
  och lade i förbifarten till
  [VLC](https://f-droid.org/packages/org.videolan.vlc/) 3.0.11 för nöjes
  skull. Du hittar VLC i F-Droids arkiv av skäl som [förklarades
  tidigare](https://f-droid.org/2018/05/11/this-week-in-fdroid-w19.html#whats-happening-in-f-droid).

* [Bubu](https://forum.f-droid.org/u/Bubu) rättade felet som hindrade många
  ikoner från att läsas in när arkivet var aktiverat. Rättningen finns i
  serverkoden, så problemet bör på magiskt vis försvinna i klienten när
  rättningen snart tas i drift och ett nytt index byggs.

* Uppdatering i sista
  stund. [Felet](https://gitlab.com/fdroid/fdroidclient/1271) som får
  uppdateringar att ständigt dyka upp igen har rättats i 1.3-alpha4!

#### Nyheter från gemenskapen

* [Öffi](https://offi.schildbach.de/) har släppts som öppen källkod! Vi
  nämnde uppståndelsen kring Öffi i [föregående
  TWIF](https://f-droid.org/2018/07/12/this-week-in-fdroid-w28.html#community-news),
  och mindre än en dag efter publiceringen släppte upphovspersonen
  [källkoden](https://gitlab.com/oeffi/oeffi) under licensen
  [GPLv3+](https://spdx.org/licenses/GPL-3.0-or-later.html). Öffi skickades
  dessutom genast in till F-Droid. Om du kan tyska hittar du mer bakgrund
  [här](https://www.golem.de/news/app-fuer-oeffentlichen-nahverkehr-oeffi-ist-open-source-geworden-1807-135517.html).

  Upphovspersonen gjorde också ett utmärkt arbete med att göra bygget [reproducerbart](https://reproducible-builds.org). Tyvärr fick det motsatt effekt eftersom F-Droid för närvarande har ett fel som hindrar publicering av reproducerbara byggen. Öffi har därför ännu inte kommit till huvudförrådet. Den goda nyheten är att du kan lägga till upphovspersonens eget förråd i F-Droid-klienten från [hämtningssidan](https://offi.schildbach.de/download.html), eller hämta AOSP-varianten av APK-filen direkt. När vi har rättat felet kan du sömlöst byta till uppdateringar från huvudförrådet tack vare reproducerbara byggen.

  Allt detta hände strax efter att den nya versionen av [Transportr](https://f-droid.org/packages/de.grobox.liberario/) 2.0 släpptes. Mer om den nedan. Nu kan du välja mellan _två_ fantastiska kollektivtrafikappar med öppen källkod!

#### Nya appar

* [Reader for
  Selfoss](https://f-droid.org/packages/apps.amine.bou.readerforselfoss/):
  RSS-läsare för Selfoss
* [Peace of
  Mind+](https://f-droid.org/packages/ca.mudar.fairphone.peaceofmind/):
  Timer för flygplansläge
* [PilferShush
  Jammer](https://f-droid.org/packages/cityfreqs.com.pilfershushjammer/):
  Blockera oönskad användning av enhetens mikrofon
* [Weather Radar](https://f-droid.org/packages/com.danhasting.radar/): App
  med anpassningsbara dopplerradarbilder i realtid
* [Taswast](https://f-droid.org/packages/com.github.aba2l.taswast/):
  Amazigh-kalender
* [Text Fiction](https://f-droid.org/packages/de.onyxbits.textfiction/):
  Tolk för interaktiv fiktion
* [AmbitSync](https://f-droid.org/packages/idv.markkuo.ambitsync/): Läs av
  Suunto Ambit-klockor och konvertera data till GPX
* [DreamDroid](https://f-droid.org/packages/net.reichholf.dreamdroid/): Styr
  Dreambox-satellitmottagare
* [Gloomy Dungeons 3D -
  Hardcore](https://f-droid.org/packages/org.zamedev.gloomydungeons1hardcore.opensource/):
  Förstapersonsskjutspel
* [LayTray](https://f-droid.org/packages/space.neothefox.laytray/):
  Layoutindikator för Blackberry-telefoner
* [PluckLockEx](https://f-droid.org/packages/xyz.iridiumion.plucklockex/):
  Lås telefonen när den rycks ur handen
* [Gloomy
  Dungeons](https://f-droid.org/packages/zame.GloomyDungeons.opensource.game/):
  Förstapersonsskjutspel

#### Uppdaterade appar

Totalt uppdaterades 75 appar den här veckan. Här är höjdpunkterna:

* [Transportr](https://f-droid.org/packages/de.grobox.liberario/) släppte
  den nya huvudversionen 2.0.0 med ett helt omarbetat användargränssnitt som
  lägger större vikt vid kartan. Den nya kartan får större utrymme. Appen
  använder den aktuella positionen som standard och reseöversikten visar en
  varningsikon om något är fel. Dessutom finns många andra nya och
  förbättrade funktioner. Appen kräver också färre behörigheter än tidigare
  och behöver inte längre åtkomst till extern lagring.

* [Delta Chat](https://f-droid.org/packages/com.b44t.messenger/) är en
  snabbmeddelandeapp som använder e-post. Version 0.19.0 är snabbare
  eftersom databaslås inte längre behövs. Den innehåller också många
  uppdaterade översättningar och visar inte längre utkast två gånger.

* [twitlatte](https://f-droid.org/packages/com.github.moko256.twitlatte/)
  uppdaterades från 1.3.0 till 1.4.1. Det går nu att rotera skärmen när du
  tittar på video. Integritetsinställningar och innehållsvarningar för
  Mastodon har lagts till.

* [Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/) 2.2 rättar
  några irriterande fel och krascher samt förbättrar de nederländska
  översättningarna.

* [Nextcloud Talk](https://f-droid.org/packages/com.nextcloud.talk2/) 2.1.2
  har släppts med förbättrad användarupplevelse, anpassningsbara
  ringsignaler, stöd för emojier, bättre hantering av närhetssensorn och
  mer.

* [Doda The Exploda](https://f-droid.org/packages/com.quaap.dodatheexploda/)
  släppte version 0.3. Doda är ett enkelt sökspel där man letar efter gömda
  föremål. Det har nivåer som passar spädbarn, barn och vuxna. I den här
  versionen har stora delar skrivits om för att göra spelet snabbare,
  särskilt på Android 8.0 och senare (Oreo).

* [LaunchTime](https://f-droid.org/packages/com.quaap.launchtime/)
  uppdaterades från 0.7.6 till 0.8.1 med många ändringar. Menyn döljs nu
  automatiskt och har fått ett förbättrat utseende. Versionen innehåller
  också animerade övergångar, felrättningar och mycket annat.

* [Periodical](https://f-droid.org/packages/de.arnowelzel.android.periodical/)
  är en menskalender som beräknar fertila dagar enligt Knaus–Ogino. Version
  1.11 har en ny design med en navigeringspanel och återinför den enkla
  listvyn med cykellängder.

* [Micropinner](https://f-droid.org/packages/de.dotwee.micropinner/) (visas
  som **New Pin** i förrådet på grund av fel) uppdaterades till
  v2.2.0. Bland ändringarna finns användning av den inbyggda växlingen
  mellan dag- och nattema, stöd för aviseringskanaler, upprensning och
  omarbetning av koden samt rättningar för Android 8 (Oreo).

* [M.A.L.P.](https://f-droid.org/packages/org.gateshipone.malp/) är en
  fjärrkontroll för musikspelaren [MPD](http://www.musicpd.org) och
  uppdaterades från 1.1.17 till 1.2.0. Ändringen ger _mycket experimentellt_
  stöd för bilder direkt i vyn och rättar ett fel vid hämtning av
  omslagsbilder.

* [Easer](https://f-droid.org/packages/ryey.easer/) uppdaterades från 0.6.7
  till 0.6.7.2 med lokaliserade namn för Dynamics, händelser som kan
  upprepas som standard, en funktion för att manuellt aktivera valfri profil
  och många felrättningar.

#### Borttagna appar

* **TSCH_BYL** (com.drhoffmannsoftware) [togs
  bort](https://gitlab.com/fdroid/fdroiddata/merge_requests/3429) helt från
  förrådet eftersom den var en
  [dubblett](https://gitlab.com/fdroid/fdroiddata/issues/1264) av
  [TSCH_BYL](https://f-droid.org/packages/de.drhoffmannsoftware/)
  (de.drhoffmannsoftware). Om du har den installerad och tror att du kan
  behöva framtida uppdateringar (det finns inga ännu) bör du kontrollera
  vilken av dem du har och byta vid behov.
* [Asura](https://f-droid.org/wiki/page/de.nico.asura) och
  [HW-Manager](https://f-droid.org/wiki/page/de.nico.ha_manager) flyttades
  till arkivet eftersom apparna [inte längre
  underhålls](https://gitlab.com/fdroid/fdroiddata/merge_requests/3452).
* Visaren för CyanogenMods
  [ändringslogg](https://f-droid.org/wiki/page/org.polaric.cyanogenmodchangelog)
  flyttades till arkivet eftersom källkoden har försvunnit och CyanogenMod
  sedan länge har lagts ned.

#### I nästa TWIF

Det finns alldeles för många appuppdateringar för att hålla reda på alla, så
vi behöver din hjälp att lyfta fram de viktiga. Vi hör förstås gärna också
om allt du gör som på något sätt rör F-Droid.

Skicka tips till [@fdroidorg@floss.social](https://floss.social/@fdroidorg)
och kom ihåg att tagga med [#TWIF](https://floss.social/tags/twif). Eller
använd [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

**Och om du vill öka chansen att din app tas med i TWIF bör du [föra en ändringslogg](https://keepachangelog.com)!**

#### Synpunkter

Synpunkter? Du når oss på
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon. Vill
du prata kan du hitta oss i #fdroid på [Freenode](https://freenode.net), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på [forumet](https://forum.f-droid.org/).
