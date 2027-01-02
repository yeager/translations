---
author: Coffee
authorWebsite: https://open.source.coffee
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
layout: post
title: 'TWIF 17 – upplagan om reproducerbara byggen och krypterad e-post'
---

Den här veckan i F-Droid 17, vecka 33, 2018

I det här numret röstar vi om Fennec-ikonen, förespråkar Mattermost, visar filutbyte via USB-minnen och SD-kort, rättar OsmAnd~, tittar på märket Utvald, använder anpassade ROM:ar och integrerar F-Droid med fediversum. Bland apparna har Tutanota kommit med och de reproducerbara byggena av Öffi och Briar äntligen släppts.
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

* Omröstningen om **Fennec-ikonen** har äntligen börjat! Arbetet stannade av
  på grund av personalbrist, men
  [Nuntius](https://forum.f-droid.org/u/Nuntius) har vänligt nog erbjudit
  sig att sköta omröstningen. [Rösta på en av dessa fina
  ikoner](https://forum.f-droid.org/t/poll-vote-on-new-icon-for-fennec/3513)!

* I [föregående TWIF]({% post_url
  2018-08-10-twif-16-the-note-taking-todo-text-editor-edition %}) nämnde vi
  att **[Rocket.Chat](https://rocket.chat)** tog in FOSS-byggvarianten från
  **[@Bubu](https://forum.f-droid.org/u/Bubu)**. Om du vill att samma sak
  ska hända för **Mattermost** så att det kan tas med i F-Droid får du gärna
  göra din röst hörd
  [här](https://github.com/mattermost/mattermost-mobile/issues/566) eller
  [här](https://mattermost.uservoice.com/forums/306457-general/suggestions/14836608-build-android-app-without-google-play-services).

* **[@\_hc](https://forum.f-droid.org/u/hans)** visade sin demonstration av
  utbyte via [USB OTG](https://en.wikipedia.org/wiki/USB_On-The-Go) och
  [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital) vid [Mozilla
  WINS-tävlingen](https://wirelesschallenge.mozilla.org). Du kan se videon
  [här](https://youtu.be/FOWrappjLsY?t=2h2m12s). (Avsnittet om [Guardian
  Project](https://guardianproject.info) är ungefär åtta minuter långt.)

* Eftersom det just nu finns få aktiva bidragsgivare till
  **F-Droid-klienten** har **[@\_hc](https://forum.f-droid.org/u/hans)**
  försökt finslipa den så att den kan vara stabil ett tag utan regelbundet
  arbete. Vi skulle verkligen föredra att fler bidrog!

* **[OsmAnd~](https://f-droid.org/packages/net.osmand.plus/)** misslyckades
  med två byggen den här veckan. **[@hague](https://gitlab.com/Hague)** har
  förhoppningsvis rättat problemen inför 3.1 med hjälp av
  **[@Bubu](https://forum.f-droid.org/u/Bubu)**.

* Det här numret av TWIF har ett experimentellt märke med texten ”Utvald”
  framför vissa appar. Berätta gärna vad du tycker och om vi kan förbättra
  eller finjustera utseendet.

#### Nyheter från gemenskapen

* **[@chinmayamahesh](https://mastodon.xyz/@chinmayamahesh)** skrev en
  [snabbguide](https://chin123.gitlab.io/fossandroid.html) om hur du frigör
  din telefon med hjälp av anpassade ROM:ar och F-Droid.

* **[@codingquark](https://mathstodon.xyz/@codingquark)** [skrev också om
  sina
  tankar](https://codingquark.com/floss/2018/07/04/android-floss-life.html)
  kring anpassade ROM:ar och undersökte hur långt man kan komma med enbart
  fri programvara med öppen källkod på Android. Om du har frågor eller
  förbättringsförslag tar skribenten gärna emot dina synpunkter.

* **[@nicoalt](https://forum.f-droid.org/u/nicoalt)** har skrivit ned [en
  idé om att integrera
  F-Droid-förråd](https://gitlab.com/NicoAlt/fdroidpub/blob/master/README.md#fdroidpub)
  med [fediversum](https://en.wikipedia.org/wiki/Fediverse). Det skulle
  kunna ge människor ett sätt att kommentera appar och skapa frivilliga
  statistikuppgifter om hur populära apparna är. Du är välkommen till
  [diskussionen](https://forum.f-droid.org/t/fdroidpub-let-apps-in-f-droid-toot-to-the-fediverse/3553)!

#### Nya appar

* **[Simple ToDo](https://f-droid.org/packages/apps.jizzu.simpletodo/)**:
  Att göra-lista med en snygg, minimalistisk design och påminnelser

* **[Device
  Locator](https://f-droid.org/packages/at.bitfire.devicelocator/)**: Hitta
  en borttappad eller stulen Android-enhet utan internetanslutning

* **[VlcFreemote](https://f-droid.org/packages/com.nicolasbrailo.vlcfreemote/)**:
  Fjärrstyr en VLC-server

* **[Event Sync for
  Facebook](https://f-droid.org/packages/cz.dvratil.fbeventsync/)**:
  Synkronisera Facebook-evenemang till din kalender

* {{ page.featured }}
  **[Öffi](https://f-droid.org/packages/de.schildbach.oeffi/)** har
  [äntligen kommit med]({% post_url
  2018-07-21-twif-13-public-transport-edition %})! För dig som inte har
  följt utvecklingen är Öffi en allt-i-ett-app för kollektivtrafik. Den
  liknar **[Transportr](https://f-droid.org/packages/de.grobox.liberario/)**
  men är ändå helt annorlunda. Den byggs
  [reproducerbart](https://reproducible-builds.org), så du kan byta från
  Öffis privata förråd till F-Droids huvudförråd utan att avinstallera!

* {{ page.featured }}
  **[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/)** har
  [kommit till F-Droid](https://tutanota.com/blog/posts/open-source-email)!
  Vi är glada över hur engagerat Tutao, företaget bakom Tutanota, är i
  F-Droid och fri programvara. De har [skrivit om appen från
  grunden](https://tutanota.com/blog/posts/secure-mail-open-source) så att
  den kunde tas med i vårt huvudförråd. De vidtar dessutom särskilda
  åtgärder för att undvika spårning, och totalsträckskryptering och
  tvåfaktorsautentisering är centrala funktioner.

  Många funktioner fungerar bäst mellan Tutanota-användare, och samverkan med vanlig e-post är mer begränsad, som man kan vänta sig. Söker du ett integritetsvänligt alternativ till Gmail med inbyggd kryptering är det ändå definitivt värt att titta närmare på.

  **Viktigt**: Den som vill byta från versionen i Play Butik till F-Droid-versionen måste avinstallera Tutanota innan den installeras från F-Droid.

* **[GPSd
  Client](https://f-droid.org/packages/io.github.tiagoshibata.gpsdclient/)**:
  Tjänst som vidarebefordrar NMEA-meddelanden till en GPSd-server

* **[OSMTracker](https://f-droid.org/packages/net.osmtracker/)**: Registrera
  GPS-spår

* **[Briar](https://f-droid.org/wiki/page/org.briarproject.briar.android)**
  kom också äntligen med! Tyvärr publicerades appen direkt i arkivet
  eftersom vi än så länge bara kan bygga den äldre versionen
  1.0.1. Lösningen är att uppgradera byggservern till Debian Stretch. Vill
  du prova appen behöver du aktivera F-Droid-arkivet i
  förrådsinställningarna. Du kan också lägga till [Briars
  förråd](https://briarproject.org/fdroid.html) och få tillgång till den
  senaste versionen. Briar byggs förresten reproducerbart, och [här kan du
  läsa hur och
  varför](https://blog.grobox.de/2018/building-briar-reproducible-and-why-it-matters/).

#### Uppdaterade appar

Totalt uppdaterades 72 appar den här veckan. Här är höjdpunkterna:

* **[Vanilla
  Music](https://f-droid.org/packages/ch.blinkenlights.android.vanilla/)**
  är en musikspelare med ett enkelt gränssnitt som liknar
  standardspelaren. Version 1.0.70 har ett alternativ för att synkronisera
  m3u-spellistor, kan läsa omslagsbilder från inbäddade taggar och har nu
  ett alternativ för att rulla fram till den aktuella låten i kövyn.

* **[Delta Chat](https://f-droid.org/packages/com.b44t.messenger/)** är en
  snabbmeddelandeapp som använder e-post för överföring. Version 0.20.0 blir
  tillförlitligare genom att kontrollera storleken innan videor, filer och
  andra bilagor skickas. Vid sändningsproblem gör den ett lämpligt antal nya
  försök, men avstår om problemet gäller storleken. Fel visas i
  meddelandeinformationen, och mycket mer har ändrats.

* En stor uppdatering från 5.6.0 till 5.8.8 för **[Persian
  Calendar](https://f-droid.org/packages/com.byagowi.persiancalendar/)**.
  Android har inget inbyggt stöd för den persiska kalendern, vilket den här
  appen tillför. Den kan nu visa enhetens kalenderhändelser och födelsedagar
  med sökfunktion, har en knapp för att lägga till en händelse och spelar
  inte upp Athan under telefonsamtal. Den behöver inte heller alltid starta
  om när du återgår från inställningarna. Många andra förbättringar och
  rättningar ingår.

* **[Taskbar](https://f-droid.org/packages/com.farmerbb.taskbar/)** har fått
  en ny huvudversion, 4.0. Appen lägger en startmeny och ett fält med senast
  använda appar ovanpå skärmen. Friformsfönster fungerar nu på Android Pie
  (9)! Stödet för Tasker har förbättrats så att du kan visa och dölja
  Taskbar samt växla visningen av startmenyn och instrumentpanelen. Andra
  nyheter är bättre hantering av standardstorlekar för fönster, snabbare
  appväxling, en bokstavsruta vid snabb rullning i startmenyn och många
  mindre visuella förbättringar.

* **[Suntimes](https://f-droid.org/packages/com.forrestguice.suntimeswidget/)**
  fick en stor uppdatering till 0.9.0. Uppdateringen byter till en annan
  datakälla som standard, med stöd för höjdberoende preciseringar. Valet av
  datakälla och datakällorna i form av insticksmoduler har förbättrats. Alla
  standardplatser får höjduppgifter och det finns ett gränssnitt för att
  ange höjd, en egen åtgärd vid långt tryck, många nya behörigheter och en
  _världskarta som visar dag, natt och månsken_. Dessutom ingår många andra
  förbättringar, rättningar och uppdaterade översättningar.
 
* **[Cythara](https://f-droid.org/packages/com.github.cythara/)** är en
  stämapparat för musikinstrument. Uppdateringen till 2.8 gör att den kan
  installeras på extern lagring. Andra senaste nyheter är en tysk
  översättning och en ny logotyp.

* **[twitlatte](https://f-droid.org/packages/com.github.moko256.twitlatte/)**
  är en klient för Twitter, Mastodon och Pleroma. Version 1.5.0 lägger till
  inställningar för att visa bilder från citerade tweets i flödet, visa
  antalet tweets per dygn bland trenderna, fälla ihop och visa text i inlägg
  med innehållsvarning och visa egna emojier vid användarnamnet. Dessutom
  finns många andra förbättringar och felrättningar.

* **[QKSMS](https://f-droid.org/packages/com.moez.QKSMS/)** är den snyggaste
  ersättaren för AOSP:s vanliga meddelandeapp som du någonsin har
  använt. Uppdateringen från 3.4.2 till 3.4.5 ger förbättrad loggning,
  anpassningsbara åtgärder när du sveper över en konversation, möjlighet att
  bjuda in vänner och att radera meddelanden från en avisering. Flera
  förbättringar och felrättningar ingår, bland annat snabbare rullning i
  hela appen.

* **[Vespucci](https://f-droid.org/packages/de.blau.android/)** är en
  redigerare för [OpenStreetMap](https://www.openstreetmap.org). Version
  11.0.2.0 uppdaterar kartbilder och översättningar, lägger till
  hastighetsgränser i geokontexten för Portugal och Tjeckien, uppdaterar OH
  Fragment, skyddar mot krascher vid layout av tomma förvalsvyer, rättar en
  regression vid återställning av tillstånd i PropertyEditor, försöker
  undvika krascher när Context är null i PresetSearch och lägger till
  `conveying` och `priority` till riktningsberoende nycklar.

* Allas favoritapp, **[Easy
  xkcd](https://f-droid.org/packages/de.tap.easy_xkcd/)**, ansluter sig till
  apparna med en [adaptiv
  ikon](https://developer.android.com/guide/practices/ui_guidelines/icon_design_adaptive).
  Andra nyheter är en förenklad kinesisk översättning, rättade
  miniatyrbilder för What-if och möjlighet att inaktivera Chrome Custom Tabs
  i inställningarna.

* **[Commons](https://f-droid.org/packages/fr.free.nrw.commons/)** är en app
  för att ladda upp bilder till Wikimedia Commons. Den uppdaterades från
  2.7.2 till 2.8.1 och lägger bland annat till automatiska
  Wikidata-redigeringar av P18 vid Nearby-uppladdning, en
  utforskningsfunktion för att bläddra bland andra Commons-bilder,
  utmärkelser för att se aktuell nivå och uppladdningsstatistik samt ett
  frågeformulär för användare vars uppladdningar ofta raderas.

* Version 0.8.13 av gruppmeddelandeappen
  **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)** har släppts
  med förhandsgranskning av media innan de skickas till ett rum, _svar_,
  automatisk komplettering av snedstreckskommandon, bättre stöd för externa
  tangentbord på nyare Android-versioner och [många andra ändringar,
  rättningar och
  förbättringar](https://github.com/vector-im/riot-android/blob/HEAD/CHANGES.rst#changes-in-riot-0813-2018-08-09).

* {{ page.featured }}
  **[Markor](https://f-droid.org/packages/net.gsantner.markor/)**, en
  textredigerare baserad på [Markdown](https://commonmark.org), släppte
  version 1.0.0 med en helt ny beskrivning och skärmbilder i F-Droid! Markor
  stöder nu ytterligare ett exportalternativ för kalenderposter, har
  förbättrad hantering av widgetar och
  [SD-kort](https://en.wikipedia.org/wiki/Secure_Digital) samt bättre
  placering av avskiljare i ShareInto. Ett blogginlägg om version 1.0.0 bör
  snart dyka upp på appens
  [webbplats](https://gsantner.net/project/markor.html).

* **[Gadgetbridge](https://f-droid.org/packages/nodomain.freeyourgadget.gadgetbridge/)**
  låter dig använda din Pebble-, Mi Band-, Amazfit Bip- eller Hplus-enhet
  utan tillverkarens programvara med sluten källkod och utan att skapa ett
  konto eller skicka dina data till tillverkarens servrar. Version 0.29.0
  ger inledande stöd för ID115 och Lenovo Watch9, visar en startbild vid
  start, centrerar enhetsikonen vertikalt i huvudvyn, har oprövat stöd för
  Googles klockapp och förbättrar stödet för Amazfit Cor och Bip.

* **[Tremotesf](https://f-droid.org/packages/org.equeim.tremotesf/)** är en
  fjärrkontrollsapp för BitTorrent-klienten
  [Transmission](https://transmissionbt.com). Version 1.8.0 ger stöd för
  Android 9 (Pie) och möjlighet att annonsera torrentfiler på nytt. Stödet
  för självsignerade certifikat och beteendet vid frånkoppling från servern
  har förbättrats, och en krasch när servrar sparas har rättats.

* **[Video Transcoder](https://f-droid.org/packages/protect.videoeditor/)**
  uppdaterades från 0.11 till 0.12 och stöder nu Android 4.4! Tidigare
  krävdes 5.0 eller senare. Video Transcoder låter dig koda om videor till
  olika format, klippa dem och extrahera ljud direkt på telefonen utan
  internetanslutning. Uppdateringen ger också stöd för egna
  videoupplösningar, tar bort de fasta upplösningarna och visar bara
  originalupplösningen samt halva och en fjärdedel av den upplösningen.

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
