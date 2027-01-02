---
author: Coffee
authorWebsite: https://open.source.coffee
layout: post
title: 'TWIF 16 – upplagan om textredigerare för anteckningar och uppgifter'
---

Den här veckan i F-Droid 16, vecka 32, 2018

I det här numret rättas närhetsdelningen, hämtningslänken gick sönder och lagades igen, byggcykeln krånglar, vi har 3 000 följare på [Mastodon](https://floss.social/@fdroidorg) och Tutanota och Rocket Chat är på väg.
<!--more-->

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

* Om du inte har märkt det ännu så gick funktionen ”närhetsdelning” sönder i
  version 1.3. [@\_hc](https://forum.f-droid.org/u/hans) gjorde en stor
  omarbetning av HTTP-hanteringen för närhetsdelning den här veckan och lade
  upp en **version 1.3.1** med rättningen. Versionen har också stöd för TLS
  1.3. Den har redan byggts och _bör_ komma med nästa
  indexuppdatering. (**Redigerat:** Den är ute nu!)

* Just nu pågår arbete med att lägga till stöd för [USB
  OTG](https://en.wikipedia.org/wiki/USB_On-The-Go) och
  [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital) i F-Droid,
  förhoppningsvis i tid till presentationen i [Mozilla
  WINS-tävlingen](https://wirelesschallenge.mozilla.org) den 14 augusti.

* Ni har varit _väldigt_ bra på att rapportera att hämtningslänken till
  F-Droid-appen var trasig den här veckan. ;) På grund av ett misstag i
  arkiveringspolicyn flyttades bygget som webbplatsen länkade till av
  misstag till arkivet. Det har rättats. Tack till alla som rapporterade
  det.

* [@Izzy](https://forum.f-droid.org/u/izzy) och
  [@licaon-kter](https://forum.f-droid.org/u/Licaon_Kter) har gjort ett
  enormt arbete med att prioritera, testa och slå samman bidrag med nya
  appar, med över 500 GitLab-aviseringar bara från dem.

* Trots två indexuppdateringar den här veckan för att rätta den trasiga
  F-Droid-länken innehöll de inga nya byggen. Den senaste uppdateringen
  innehöll dock nya byggen. Orsaken är ännu okänd. Sammantaget har
  byggcykeln inte fungerat så bra som vi skulle vilja.

* Även webbplatsens byggprocess verkar ha gått sönder, vilket innebär att
  webbplatsen inte kan uppdateras just nu. Om du läser det här har det
  uppenbarligen rättats.

* Vi passerade 3 000 följare på [Mastodon](https://floss.social/@fdroidorg)
  i tisdags! Även om vi inte officiellt spårar något verkar antalet växa
  stadigt på naturlig väg. Det är svårt att säga om det främst beror på att
  nya personer går med i Mastodon eller att befintliga användare hittar
  oss. Jag hoppas att det är en bra blandning av båda.

#### Nyheter från gemenskapen

* **[Tutanota](https://tutanota.com)**, en tjänst för krypterad e-post,
  arbetade med oss för att [få med sin Android-app i
  F-Droid](https://tutanota.com/blog/posts/release-notes-3-35). Ändringarna
  har redan slagits samman och vi hoppas snart kunna meddela att den
  faktiskt finns tillgänglig.

* [@Bubu](https://chaos.social/@Bubu) berättar att
  **[Rocket.Chat](https://github.com/RocketChat/Rocket.Chat.Android)** har
  slagit samman hans FOSS-byggvariant, vilket innebär att det finns goda
  chanser att nästa version kommer till F-Droid. Han berättade också att
  samarbetet med dem varit mycket positivt och att de till och med slutförde
  arbetet själva.

#### Nya appar

* [open-event-android](https://f-droid.org/packages/com.eventyay.attendee/):
  Evenemangsapp för att hitta evenemang i närheten
* [eventyay
  organizer](https://f-droid.org/packages/com.eventyay.organizer/): App för
  evenemangshantering för arrangörer på eventyay-plattformen
* [log28](https://f-droid.org/packages/com.log28/): Enkel och avskalad
  menskalender
* [Ellaism](https://f-droid.org/packages/com.outdoordevs.ellaism.wallet/):
  Mobil plånbok för Ellaism
* [Carnet](https://f-droid.org/packages/com.spisoft.quicknote/): Kraftfull
  anteckningsapp med synkronisering
* [BwareArea](https://f-droid.org/packages/fr.byped.bwarearea/):
  GPS-baserade aviseringar om platser av intresse utan internetanslutning,
  med överlägg
* [Stethox](https://f-droid.org/packages/org.schabi.stethox/): Xposed-modul
  som lägger till Stetho i varje app
* [DNS Hero](https://f-droid.org/packages/com.gianlu.dnshero/): Granska
  DNS-zoner som en superhjälte
* [MetalabDoorWidget](https://f-droid.org/packages/com.zoffcc.applications.metalab_open_widget/):
  Visar om dörren är öppen eller stängd på Metalab i Wien
* [Music](https://f-droid.org/packages/com.maxfour.music/): Lättviktig
  musikspelare i Material-stil baserad på Phonograph
* [MyMusicQoE](https://f-droid.org/packages/pt.ipleiria.mymusicqoe/): En
  avgrening av ultrasonic för utvärdering av upplevelsekvalitet
* [PasteBin](https://f-droid.org/packages/com.anoopknr.pastebin/): Klientapp
  för Ubuntu pastebin
* [Rosary](https://f-droid.org/packages/org.example.rosary/): En mycket
  enkel app som hjälper kristna att be rosenkransen
* [Sun
  Time](https://f-droid.org/packages/com.gitlab.kreikenbaum.suntime.fdroid/):
  Anpassa din dygnsrytm till solen
* [Weather Widget](https://f-droid.org/packages/nl.implode.weer/): Lägg till
  en widget med en väderprognos för 5–7 dagar på startskärmen

(Tack till [@licaon-kter](https://forum.f-droid.org/u/Licaon_Kter) för att
ha tagit med ändringar från indexuppdateringen i sista minuten!)

#### Uppdaterade appar

Totalt uppdaterades 43 appar den här veckan. Här är höjdpunkterna:

* [uNote](https://f-droid.org/packages/app.varlorg.unote/) är en lättviktig
  och avskalad anteckningsapp. Version 1.5.0 rättar sökningen och andra
  irriterande fel.

* [TEdit](https://f-droid.org/packages/com.atr.tedit/) är en enkel
  textredigerare med grafisk filbläddrare och stöd för flera filer. Version
  2.1.3 rättar ett problem när filer öppnas i TEdit från en extern app.

* [Lyrically](https://f-droid.org/packages/com.shkmishra.lyrically/) kan
  visa sångtexter ovanpå valfri app. Version 0.54 lägger till ett färgval
  för olika gränssnittselement, möjlighet att tvinga fram en ny hämtning av
  sångtexter och ett alternativ för att stänga av sökning efter
  uppdateringar.

* [Contacts](https://f-droid.org/packages/com.simplemobiletools.contacts/)
  är en enkel app för att skapa och hantera kontakter från valfri
  källa. Uppdateringen från 4.1.0 till 4.2.1 lägger till en flik för senaste
  samtal, möjlighet att välja vilka flikar som visas, en valfri
  bekräftelseruta för samtal och flera andra förbättringar av gränssnittet,
  stabiliteten och prestandan.

* [Termux](https://f-droid.org/packages/com.termux/) 0.65 har en ny [adaptiv
  ikon](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive)
  för Android 8 och senare samt stöder att funktionstangenten kombineras med
  piltangenterna, åtminstone på Gemini PDA.

* [Waistline](https://f-droid.org/packages/com.waist.line/) fick en stor
  uppdatering från 1.0.2 till 2.1.0! Appen för matdagbok och kaloriräkning
  har i stort sett skrivits om helt, med [för många ändringar för att räkna
  upp dem](https://github.com/davidhealey/waistline/releases).

* [Pix-Art Messenger](https://f-droid.org/packages/de.pixart.messenger/),
  den [andra](https://f-droid.org/packages/eu.siacs.conversations/)
  chattklienten för XMPP, lämnade betastadiet med 2.1.0 och fick många
  förbättringar. Bland dem finns bättre gruppchatt och möjlighet att ladda
  upp en gruppbild till kompatibla servrar, en expertinställning för
  direktsökning, inklistring som citat samt flera andra
  gränssnittsförbättringar och felrättningar.

* [Simpletask](https://f-droid.org/packages/nl.mpcjanssen.simpletask/), en
  omfattande hanterare för att göra-listor baserad på
  [GTD](https://en.wikipedia.org/wiki/Getting_Things_Done) och formatet
  [todo.txt](http://todotxt.com), fick en stor uppdatering i 10.2.0. Bland
  de viktigaste ändringarna har uppdateringar av gränssnittet och händelser
  gjorts om för bättre prestanda. Sparade filter lagras nu i
  inställningarna, vilket bör rätta de flesta problemen med dem. Några andra
  förbättringar rör Nextcloud och gäller inte versionen utan molnintegration
  i F-Droid.

* [Trireme for Deluge](https://f-droid.org/packages/org.deluge.trireme/),
  ett gränssnitt för Deluges torrenttjänst, släpptes i version 0.9. Det går
  nu att lägga till torrentfiler och använda magnetlänkar och
  torrentadresser från webbläsaren. Även seedningstid och tidpunkt för
  slutförande visas.

* [Movie DB](https://f-droid.org/packages/org.notabug.lifeuser.moviedb/), en
  filmdatabas för både online- och offlineläge, fick version 2.1.0 med
  främst felrättningar och gränssnittsförbättringar. Nyheterna omfattar
  filter som sparas, visning av premiärdatum, rekommenderade filmer i
  stället för liknande filmer och möjlighet att hämta filmuppgifter på nätet
  på ett annat språk än standardspråket.

* [Loyalty Card
  Keychain](https://f-droid.org/packages/protect.card_locker/), en hanterare
  för butiks- och lojalitetskort med streckkoder, släpptes i version 0.24
  med en inställning för skärmens ljusstyrka när en streckkod visas samt nya
  grekiska och slovenska översättningar.

* [Meditation
  Assistant](https://f-droid.org/packages/sh.ftp.rocketninelabs.meditationassistant.opensource/)
  uppdaterades från 1.4.7 till 1.5.0. Helskärmsinställningen delades upp i
  tre alternativ, appen följer nu volyminställningen och funktionen ”stäng
  av skärmen” togs bort eftersom den kräver
  administratörsbehörighet. **Viktigt**: Flera har rapporterat att 1.5.0
  kraschar direkt vid start. Felet har rättats i 1.5.1, som snart bör finnas
  i F-Droid om den inte redan gör det när du läser detta.

* [Telegram](https://f-droid.org/packages/org.telegram.messenger/)
  uppdaterades från 4.6.0 till 4.9.0 när ny källkod släpptes. Det omfattar
  Telegram Passport, förslag på platser och sökning i versioner med öppen
  källkod, rättningar av platsdelning, https för kartbilder och förstås allt
  från Telegram 4.7 och 4.8.

#### I nästa TWIF

Hej utvecklare! Vet ni vad som vore bra att göra för ert projekt? [För en
ändringslogg](https://keepachangelog.com)! Då kan människor snabbt förstå
vad som ändrats i er programvara. Finns det något värt att uppmärksamma där
kan det komma med i nästa TWIF!

Ändringsloggar är bra, men glöm inte att skicka in era tips! Det finns
alldeles för många appuppdateringar för att hålla reda på alla och vi tar
gärna emot hjälp med att lyfta fram de viktiga. Berätta förstås också om
allt ni gör som på något sätt rör F-Droid!

Skicka tips till [@fdroidorg@floss.social](https://floss.social/@fdroidorg)
och kom ihåg att tagga med [#TWIF](https://floss.social/tags/twif). Eller
använd [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

#### Synpunkter

Synpunkter? Du når oss på
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon. Vill
du prata kan du hitta oss i #fdroid på [Freenode](https://freenode.net), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på [forumet](https://forum.f-droid.org/).
