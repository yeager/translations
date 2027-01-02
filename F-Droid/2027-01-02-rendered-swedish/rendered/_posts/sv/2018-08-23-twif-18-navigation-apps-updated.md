---
author: Blendergeek
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
layout: post
title: 'TWIF 18 – navigeringsapparna uppdateras'
---

Den här veckan i F-Droid 18, vecka 34, 2018.

Höjdpunkter är 11 nya appar, stora uppdateringar av OsmAnd och Maps, kommande föredrag på F/LOSS-konferenser och en inledande diskussion om att decentralisera skapandet av F-Droids index.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett **[förråd](https://f-droid.org/packages/)** med verifierade **[fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software)**, en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.


#### Kommande konferenser
Medlemmarna i F-Droids gemenskap gillar att komma ut och sprida kunskap om
F-Droid. Nextcloud Conference i Berlin började i dag och
**[@Bubu](https://chaos.social/@Bubu)** ska hålla ett föredrag om Nextcloud
på lördag. Efter föredraget finns presentationsbilderna på den här
**[länken](https://bubu1.eu/fdroid_lightning_talk_nextcloudconf.pdf)**. Före
föredraget leder länken till en 404-sida, så ha tålamod. För två år sedan
höll **[@_hc](https://forum.f-droid.org/u/hans)** ett föredrag på FOSDEM
2016 om hur F-Droid kan skydda användarnas integritet och hjälpa dem att
kringgå censur. @Bubu hoppas att F-Droid kan återvända till FOSDEM 2019. Han
hoppas kunna hålla ett föredrag och kanske ha en egen F-Droid-monter. @Bubu
har startat en **[tråd](https://forum.f-droid.org/t/fosdem-2019/3652)** på
forumet för att diskutera planerna för FOSDEM 2019.

#### Decentraliserad indexgenerering
**[@Tovok](https://blog.grobox.de/)** från IRC-kanalen #fdroid-dev har börjat fundera på sätt att decentralisera skapandet av indexet för F-Droids huvudförråd. Eftersom det verkar vara ett nytt problem behövs ett nytt protokoll. Målet är att protokollet ska kunna bygga förrådets index reproducerbart och decentraliserat utan att förlita sig på betrodda parter. Om intresset är tillräckligt stort kanske @Tovok skriver ett blogginlägg om idéerna för decentraliserad indexgenerering.


#### Tillagda appar

* **[LaaNo](https://f-droid.org/packages/com.bytesforge.linkasanote/)**:
  Koppla anteckningar till länkar och synkronisera dem med Nextcloud
* **[IPCam Demo](https://f-droid.org/packages/com.github.niqdev.ipcam/)**:
  Strömma MJPEG-video på Android
* **[FIND3
  Scanner](https://f-droid.org/packages/com.internalpositioning.find3.find3app/)**:
  Sök efter Bluetooth och Wi-Fi för FIND3
* **[Wanicchou](https://f-droid.org/packages/com.waifusims.wanicchou/)**:
  Japansk-japansk ordbok på nätet med stöd för Anki
* **[wownerujo](https://f-droid.org/packages/com.wownero.wownerujo/)**:
  Plånbok för Wownero
* **[Meshenger](https://f-droid.org/packages/d.d.meshenger/)**: En
  meddelandeapp med öppen källkod för direktkommunikation mellan användare
* **[OpenUntis](https://f-droid.org/packages/de.perflyst.untis/)**: En
  alternativ klient med fri källkod för schemasystemet Untis
* **[AnExplorer
  Pro](https://f-droid.org/packages/dev.dworks.apps.anexplorer.pro/)**:
  Samlade verktyg för filhantering
* **[Mundraub](https://f-droid.org/packages/eu.quelltext.mundraub/)**:
  Inofficiell app för Mundraub.org
* **[Techahashi](https://f-droid.org/packages/negativedensity.techahashi/)**:
  Avskalat presentationsverktyg med Takahashi-metoden och tekniska
  förbättringar
* **[OpenFool](https://f-droid.org/packages/ru.hyst329.openfool/)** är en
  fri implementation av kortspelet Fool (Durak) med öppen källkod för
  datorer och Android.

11 appar lades till

#### Uppdaterade appar

Totalt uppdaterades 62 appar den här veckan. Här är höjdpunkterna.

* {{ page.featured }}
  **[Maps](https://f-droid.org/packages/com.github.axet.maps/)** är en
  offlineapp för OpenStreetMap. Version 8.3.5-3 ger äntligen en rättning som
  låter användare logga in på OpenStreetMap.org och redigera kartan.
* Alla älskar SimpleMobileTools från Tibor
  Kaputa.
  **[Gallery](https://f-droid.org/packages/com.simplemobiletools.gallery/)**
  4.6.1 stöder nu SVG-bilder och är därmed en av få Android-appar som gör
  det. Stödet för att visa bilder i helskärm och andra mindre delar av
  användarupplevelsen har också förbättrats.
* {{ page.featured }} **[A Photo
  Manager](https://f-droid.org/packages/de.k3b.android.androFotoFinder/)**,
  galleriappen med stöd för taggar och omfattande OpenStreetMap-integration,
  har fått en stor uppdatering till 0.7.0 med nya ikoner. Bland de större
  förbättringarna finns ett nytt sökfält för foton och en datumväljare för
  att välja ”virtuella album” från mappväljaren eller en filhanterare. En
  kommande rättningsversion, 0.7.1, ska nästa vecka rätta funktionen ”visa i
  nytt galleri/karta” som inte fungerar.
* **[Bitcoin Wallet
  [testnet3]](https://f-droid.org/packages/de.schildbach.wallet_test/)**,
  som endast finns i testförrådet, uppdaterades från 6.29 till 6.30 och
  byggs nu reproducerbart.
* **[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/)**, en klient
  för krypterad e-post, kom till F-Droid förra veckan och har redan fått en
  mindre rättningsversion. Uppdateringen från 3.35.13 till 3.36.1 rättar ett
  fel i dialogrutan för tvåfaktorsautentisering och några andra mindre
  stabilitets- och prestandaproblem.
* Även om en del användare undviker Youtube erbjuder F-Droid flera
  högkvalitativa appar med öppen källkod för att titta på många
  Youtube-videor.
  **[SkyTube](https://f-droid.org/packages/free.rm.skytube.oss/)** fick en
  stor uppdatering till 2.9.0 med mängder av nyheter, bland annat blockering
  av videor, gester för volym och ljusstyrka, sökhistorik, en ny
  videospelare, bättre video- och spellistestöd samt en ny ikon.
* {{ page.featured }}
  **[OsmAnd~](https://f-droid.org/packages/net.osmand.plus/)** uppdaterades
  från 3.0.4 till 3.1.6. Den mest spännande ändringen är förbättrad
  OSM-redigering. Nu kan användare ändra taggar på objekt med flera noder i
  OSM, exempelvis byggnader och vägar. Tidigare gick det bara att ändra
  punktobjekt. Andra ändringar omfattar en rättning för OSM-anteckningar och
  omarbetade, förbättrade Wikivoyage- och Wikipedia-artiklar på franska och
  italienska.
* **[Gadgetbridge](https://f-droid.org/packages/nodomain.freeyourgadget.gadgetbridge/)**
  låter dig kommunicera med många slags enheter, bland annat Pebble, Mi
  Band, Amazon Bip och Hplus. Version 0.29.1 förbättrar språk- och
  aviseringsstödet för Mi Band 3 och inleder arbetet med statistik över när
  sömnen börjar och slutar.
* **[OpenFoodFacts](https://f-droid.org/packages/openfoodfacts.github.scrachx.openfood/)**
  tillhandahåller en offentlig databas med livsmedelsingredienser,
  allergener och näringsvärden. Version 2.9.0 låter användare redigera alla
  produkter i Open Pet Food Facts. Den ger också nya översättningar till
  bland annat slovakiska, hebreiska, spanska, arabiska, nederländska,
  ungerska och vietnamesiska. OpenBeautyFacts och OpenPetFoodFacts fick
  liknande uppdateringar.
* **[Tremotesf](https://f-droid.org/packages/org.equeim.tremotesf/)**,
  fjärrstyrningsappen för BitTorrent-klienten Transmission, uppdaterades
  till 1.8.1. Uppdateringen rättar en krasch vid frånkoppling från en
  server.
* Android-agenten för inventering,
  **[Inventory](https://f-droid.org/packages/org.flyve.inventory.agent/)**,
  fick version 1.0. Den stora uppdateringen ger möjlighet att frivilligt
  dela data anonymt, en ny huvudvy, ett omarbetat gränssnitt och moderna
  behörighetsdialogrutor för Android.

#### I nästa TWIF

Hej utvecklare! Vet ni vad som vore bra att göra för ert projekt? **[För en
ändringslogg](https://keepachangelog.com)**! Då förstår människor snabbt vad
som ändrats i er programvara. Finns det något värt att uppmärksamma där kan
det komma med i nästa TWIF!

Ändringsloggar är bra, men glöm inte att skicka in era tips! Det finns
alldeles för många appuppdateringar för att hålla reda på alla och vi tar
gärna emot hjälp med att lyfta fram de viktiga. Berätta förstås också om
allt ni gör som på något sätt rör F-Droid!

Skicka tips till
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** och kom ihåg
att tagga med **[#TWIF](https://floss.social/tags/twif)**. Eller använd
**[tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread)** på
forumet. Sista tid för nästa TWIF är torsdag kl. 12.00 UTC.

#### Synpunkter

Synpunkter? Du når oss på
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** på
Mastodon. Vill du prata hittar du oss i #fdroid på
**[Freenode](https://freenode.net)**, i Matrix via
**[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)**
eller på **[Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA)**. Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet](https://forum.f-droid.org/)**.

#### Efterord

Ge gärna **[Coffee](https://open.source.coffee)** en applåd och tacka för
att ha skrivit de senaste 17 TWIF-numren.
