---
author: Coffee
authorWebsite: https://forum.f-droid.org/u/coffee
layout: post
title: 'Den här veckan i F-Droid, vecka 18'
---

Hej allihop! Ni har berättat att ni gillade den första
[#twif](https://floss.social/tags/twif), så här kommer en till!

[F-Droid](https://f-droid.org/) är en installerbar
[katalog](https://f-droid.org/packages/) med
[FOSS](https://en.wikipedia.org/wiki/Free_and_open-source_software) (fri
programvara med öppen källkod) för Android. Med
[klienten](https://f-droid.org/packages/org.fdroid.fdroid/) kan du enkelt
bläddra bland appar, installera dem och hålla reda på uppdateringar på din
enhet. Här listar vi viktiga händelser i och kring F-Droid under den gångna
veckan.

#### Vad händer i F-Droid?

* F-Droid-klienten v1.3-alpha0 finns nu tillgänglig. Den har nya
  inställningar för Wi-Fi och mobildata, vilket var en av prioriteringarna
  för finansieringen från [Viento](https://guardianproject.info/wind/): att
  få F-Droid att fungera bättre på billiga enheter med långsamma eller dyra
  anslutningar och litet lagringsutrymme.

  Som nämndes i [föregående TWIF]({{ site.baseurl }}/2018/04/27/this-week-in-fdroid.html) stöder v1.3 inte längre Android 2.3.3 eller 3.x. Android 4.0 är nu minimum. Det gjorde att vi kunde uppdatera massor av saker och slopa våra egna anpassade förgreningar.

* [Bubu](https://forum.f-droid.org/u/Bubu) har arbetat med att få
  [appen](https://github.com/RocketChat/Rocket.Chat.Android)
  [Rocket.Chat](https://rocket.chat) till F-Droid. FOSS-varianten väntar
  just nu på att granskas av ursprungsprojektets utvecklare. Den saknar
  push-aviseringar men fungerar annars bra.

* Formateringen på söksidan gick sönder i onsdags och rättades igen på
  torsdagen.

* Felen med ”error getting index file” och de arabiska namnen har
  rättats. Du kan byta tillbaka till det nya indexformatet om du använde det
  gamla som tillfällig lösning.

* Tja, nästan. Det visade sig att bytet mellan det gamla och det nya
  indexformatet avslöjade ett annat fel där ett index skapades i fel
  tidszon. Tillsammans med skyddet mot nedgradering av index gör det att
  F-Droid vägrar uppdatera och visar felet ”index.jar older than current
  index”.

  Det här rättades för f-droid.org förra veckan, men det påverkar även alla tredjepartsförråd. Vi försöker snart få ut en felrättningsversion av fdroidserver. Under tiden är felet rättat i fdroidserver@master, som kommer att rätta indexet i ditt förråd.

* Vi har nästan 1 900 följare på
  [Mastodon](https://floss.social/@fdroidorg)!

* Tack till alla som föreslog appar att lyfta fram. Det har varit till stor
  hjälp! Tyvärr gick det inte att ta hand om några förslag eftersom apparna
  i fråga inte uppdaterades den här veckan. Hoppas det går bättre nästa
  gång!

#### Nyheter från gemenskapen
* [Briar](https://briarproject.org/) lämnar betastadiet och har släppt en
  versionskandidat för 1.0. Briar är en meddelandeapp för aktivister,
  journalister och alla andra som behöver ett säkert, enkelt och robust sätt
  att kommunicera. Den kan fungera via wifi och Bluetooth även när internet
  ligger nere. Den har inbyggt Tor-stöd, privata chattar, forum och
  bloggar. Mer är på väg, som kriskartläggning och gemensam
  dokumentredigering.

  Briar finns ännu inte i F-Droids huvudförråd eftersom vi har fastnat på [problem med reproducerbara byggen](https://code.briarproject.org/akwizgran/briar/issues/164). Om du vill prova det redan nu kan du [lägga till Briars förråd i F-Droid](https://briarproject.org/fdroid.html).

* Vi nämndes i en BuzzFeed-artikel om [hur appar säljer dina
  uppgifter](https://www.buzzfeed.com/nicolenguyen/how-apps-take-your-data-and-sell-it-without-you-even).
  _”[...] Kwet föreslår också att Android-användare provar F-Droid App
  Store, eftersom den erbjuder appar utan spårning och har en strikt
  granskningsprocess.”_

#### Nya appar

* [Mattermost
  Classic](https://f-droid.org/packages/com.mattermost.mattermost/): Säker
  meddelandehantering på arbetsplatsen.
* [WireGuard](https://f-droid.org/packages/com.wireguard.android/): Säker
  VPN-tunnel av nästa generation.
* [ReoTwé](https://f-droid.org/packages/de.digisocken.reotwe/):
  Minimalistisk mikrobloggsklient på låg nivå för Twitter.
* [Open Map](https://f-droid.org/packages/org.osmdroid/): Kartvisare som
  använder kartplattor från OpenStreetMap. osmdroid är en nästan fullständig
  och fri ersättning för Androids klass MapView (v1-API). Det här är den
  medföljande demoappen.
* Alfaversion av
  [ObscuraCam](https://f-droid.org/packages/org.witness.sscphase1/). Med
  ObscuraCam kan du sudda ut och dölja ansikten i dina foton och videor.
* [Seguime](https://f-droid.org/packages/pc.javier.seguime/): Följ var din
  enhet befinner sig utan att behöva följa efter den.

#### Uppdaterade appar

Hela 59 appar har uppdaterats! Här är några av höjdpunkterna.

* **Uppdatera
  [Conversations](https://f-droid.org/packages/eu.siacs.conversations/)
  omedelbart!** Ett kritiskt säkerhetsproblem rättades i 2.1.4.

  Conversations Legacy och Conversations före 2.0.0 påverkas inte.

* [Altcoin
  Prices](https://f-droid.org/packages/eu.uwot.fabio.altcoinprices/)
  uppdaterades från 1.4.17 till 1.5.2 med omarbetat användargränssnitt och
  felrättningar.

* [DAVdroid](https://f-droid.org/packages/at.bitfire.davdroid/) 1.11.1
  rättar en minnesläcka som hade orsakat problem med kontaktsynkroniseringen
  och innehåller några mindre förbättringar.

* Den nya versionen av
  [Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/) (1.8.8)
  finns på F-Droid. Uppdateringen förbättrar identifieringen av
  utm-parametrar och rättar problemet med uppladdning när profilen
  redigeras.

* [PySolFC](https://f-droid.org/packages/org.lufebe16.pysolfc/) uppdaterades
  från 0.8 till 2.2.0. Utvecklingen av Python-källkoden har nyligen
  återupptagits efter ett åttaårigt uppehåll med hjälp av ett
  [GitHub-projekt](https://github.com/shlomif/PySolFC) och andra
  resurser. Den nya versionen ger stöd för Python 3.x och innehåller andra
  förbättringar.

* [MTG Familiar](https://f-droid.org/packages/com.gelakinetic.mtgfam/)
  uppdaterades från 3.4.6 till 3.5.0, nu med [kontroll av om kortlekar är
  tillåtna](https://github.com/AEFeinstein/mtg-familiar/issues/206),
  [sökning efter
  vattenstämpel](https://github.com/AEFeinstein/mtg-familiar/issues/306),
  [Pauper](https://github.com/AEFeinstein/mtg-familiar/issues/366), [Energy
  på
  manapoolssidan](https://github.com/AEFeinstein/mtg-familiar/issues/367),
  flera omskrivningar av kod under huven och en rad vanliga felrättningar.

* [Nextcloud dev](https://f-droid.org/packages/com.nextcloud.android.beta/)
  uppdaterades till 20180427. Uppdateringen rättar ett irriterande problem
  som fick appen att krascha vid varje automatisk uppladdning.

* [Riot.im](https://f-droid.org/packages/im.vector.alpha/). Från 0.8.7 är
  insamlingen av användningsstatistik avstängd som standard, så den räknas
  inte längre som en antifunktion! Det gäller dock bara nya
  installationer. Om du redan har installerat appen och vill avstå från
  sådan insamling kan du stänga av den i inställningarna. Andra höjdpunkter
  är stöd för klistermärken i **skrivskyddat** läge och att aviseringar åter
  kan svepas bort.

  Och om du inte vill att Riot ska avslutas i bakgrunden behöver du inaktivera batterioptimeringen för appen och aktivera bakgrundssynkronisering i inställningarna. Observera att bakgrundssynkroniseringen stängs av igen om du inte inaktiverar batterioptimeringen!

* [Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)
  uppdaterades från 1.6.1 till 1.7.0 med stöd för de särskilda gränser för
  inläggslängd som vissa instanser har, nya och uppdaterade översättningar
  samt felrättningar. För att kopiera innehållet i ett inlägg till urklipp
  behöver du nu trycka länge på det.

* [WaveUp](https://f-droid.org/packages/com.jarsilio.android.waveup/) 2.0.0
  innehåller nu en förgrundstjänst med en obligatorisk avisering som kan
  döljas. Det hindrar systemet från att avsluta den på Android 8 (Oreo).

* [AFWall+](https://f-droid.org/packages/dev.ukanth.ufirewall/) uppdaterades
  från 2.9.8 till 2.9.9
* [Gadgetbridge](https://f-droid.org/packages/nodomain.freeyourgadget.gadgetbridge/)
  uppdaterades från 0.26.1 till 0.26.2
* [Markor](https://f-droid.org/packages/net.gsantner.markor/) uppdaterades
  från 0.3.5 till 0.3.6
* [Tasks](https://f-droid.org/packages/org.tasks/) uppdaterades från 5.3.6
  till 6.0.5
* [The Light](https://f-droid.org/packages/org.hlwd.bible/) uppdaterades
  från 2.13 till 3.0

#### Arkiverade appar

Inga appar flyttades till arkivet den här veckan.

#### I nästa TWIF

Vi kommer förstås att ha fler nyheter från F-Droids kärnteam, men vi vill
också ta med nyheter från det bredare ekosystemet. Om du arbetar med något
som rör F-Droid, vill berätta om din app som uppdateras eller nyligen tagits
med i F-Droid, eller har nyheter om F-Droid, hör av dig!

Lägg gärna upp bidrag i [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på forumet
eller nämn [@fdroidorg@floss.social](https://floss.social/@fdroidorg) och
tagga [#fdroid](https://floss.social/tags/fdroid) i ditt inlägg.

Synpunkter? Prata med oss i #fdroid på [Freenode](https://freenode.net/), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade. Du kan också delta i diskussionen på
[forumet](https://forum.f-droid.org/), [skriva på
Mastodon](https://floss.social/@fdroidorg) eller, om du absolut måste,
[twittra till oss](https://twitter.com/fdroidorg).

