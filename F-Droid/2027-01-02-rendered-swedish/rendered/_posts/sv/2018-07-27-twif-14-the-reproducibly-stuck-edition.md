---
author: Coffee
authorWebsite: https://open.source.coffee
layout: post
title: 'TWIF 14 – upplagan där reproducerbara byggen fortfarande fastnar'
---

Den här veckan i F-Droid 14, vecka 30, 2018

I det här numret har appbeskrivningarna i förrådet förbättrats, testare av
beta 5 är välkomna och arbetet med reproducerbara byggen har fortfarande
fastnat.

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

* [Izzys](https://forum.f-droid.org/u/izzy) uppdaterade appbeskrivningar har
  nu slagits samman helt. Du får fler detaljer och bättre möjligheter att
  avgöra vad en app gör.

* Alfaversion 5 av
  [F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/) har släppts och
  bör innehålla många rättningar utan nya fel. Om du kan tänka dig att köra
  alfaprogramvara får du gärna hjälpa till att testa och rapportera problem
  i [ärendehanteraren](https://gitlab.com/fdroid/fdroidclient/issues)!

* Trots att felet som förstörde publiceringssteget för alla appar hade
  rättats hade Öffi och Briar fortfarande inte publicerats, trots att de
  både byggdes _och_ verifierades. Det verkar finnas något problem med
  byggservern, som bara [CiaranG](https://ciarang.com) har full åtkomst
  till. Ärendet är blockerat i väntan på återkoppling från
  [CiaranG](https://ciarang.com).

#### Nyheter från gemenskapen

Inga nyheter den här veckan. Skicka gärna dina tips till
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) och tagga dem med
[#TWIF](https://floss.social/tags/twif).

#### Nya appar

* [ToxCon 2018
  Schedule](https://f-droid.org/packages/com.zoffcc.fahrplan.toxcon/): Lista
  över föredrag på ToxCon 2018
* [Pix-Art Messenger](https://f-droid.org/packages/de.pixart.messenger/): En
  chattklient för Jabber/XMPP och en avgrening av
  [Conversations](https://f-droid.org/packages/eu.siacs.conversations/)
* [Trireme for Deluge](https://f-droid.org/packages/org.deluge.trireme/):
  Lättviktig klient för Deluges torrenttjänst

#### Uppdaterade appar

Totalt uppdaterades 40 appar den här veckan. Här är höjdpunkterna:

* [KeePass DX](https://f-droid.org/packages/com.kunzisoft.keepass.libre/),
  en säker lösenordshanterare för flera format och en avgrening av
  [KeePassDroid](https://f-droid.org/packages/com.android.keepass/),
  uppdaterades från 2.5.0.0beta11-libre till
  2.5.0.0beta15-libre. Uppdateringen rättar fingeravtrycksigenkänningen och
  innehåller många förbättringar av användarupplevelsen, nya ikoner,
  felrättningar och minnesoptimering.

* [Anuto TD](https://f-droid.org/packages/ch.logixisland.anuto/) är ännu ett
  fult tornförsvarsspel för Android, med häpnadsväckande handritad grafik
  och följsamt spelflyt. Version 0.4 förbättrar spelbalansen, innehåller en
  startguide och sparar spelstatus om Android avslutar appen.

* [TV KILL](https://f-droid.org/packages/com.redirectapps.tvkill/) stänger
  av TV-apparater som stöds med enhetens inbyggda IR-sändare. Version 1.3.1
  har en ny serverdel, rättningar av widgetar, en förbättrad
  förloppsdialogruta, en mer strukturerad inställningsvy och en rättning av
  ett fel som fick aviseringen att visas utan anledning.

* [Mysplash](https://f-droid.org/packages/com.wangdaye.mysplash/) är en
  lättviktig klient för bildwebbplatsen
  [Unsplash](https://unsplash.com). Version 3.3.7 drogs tillbaka eftersom
  upphovspersonen tog bort API-nycklarna från källkoden och
  Unsplash-tjänsten inte fungerar utan dem. Automatisk uppdatering
  inaktiverades, så version 3.3.3 verkar bli den senaste i F-Droid ett tag
  framöver.

* [Transportr](https://f-droid.org/packages/de.grobox.liberario/) har släppt
  en rättningsversion, 2.0.1, som använder VVT i stället för IVB-nätverket
  och rättar stödet för KVV-nätverket och flera krascher.

* [VoIP.ms SMS](https://f-droid.org/packages/net.kourlas.voipms_sms/) låter
  dig skicka och ta emot sms med ditt VoIP.ms-konto. Version 0.6.1-fdroid
  stöder aviseringsfunktionerna i Android O, använder transaktioner för att
  förhindra databasskador och innehåller andra förbättringar och
  felrättningar. Nu krävs dessutom Android 5.0 eller senare.

* [CrossWords](https://f-droid.org/packages/org.eehouse.android.xw4/) är ett
  plattformsoberoende spel med samma regler som Scrabble och uppdaterades
  från 4.4.131 till 4.4.138. Uppdateringen innehåller många förbättringar av
  användarupplevelsen, uppdaterade översättningar samt rättningar av
  krascher och andra fel.

* [NewPipe](https://f-droid.org/packages/org.schabi.newpipe/), den
  lättviktiga Youtube-klienten, uppdaterades från 0.13.5 till 0.13.7 och kan
  nu ångra borttagning av hämtade filer. Den har också flera
  gränssnittsförbättringar och felrättningar.

#### Borttagna appar

* [Timber](https://f-droid.org/wiki/page/naman14.timber), en musikspelare i
  Material Design-stil, flyttades till arkivet eftersom utvecklaren verkar
  ha tappat intresset för F-Droid-byggen och inte längre tillhandahåller en
  variant med fri och öppen källkod. [Vanilla
  Music](https://f-droid.org/packages/ch.blinkenlights.android.vanilla/) kan
  vara ett alternativ.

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
