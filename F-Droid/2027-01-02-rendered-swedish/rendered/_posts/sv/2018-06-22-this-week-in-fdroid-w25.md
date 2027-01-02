---
author: Bubu
authorWebsite: https://forum.f-droid.org/u/Bubu
layout: post
title: 'Den här veckan i F-Droid, vecka 25'
---

Bubu sammanställde veckans nyheter i all hast. Jag har nog missat en del.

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

* [Torsten](https://gitlab.com/grote) har fortsatt arbeta med att åtgärda
  problem med reproducerbara byggen för Android. Han öppnade ett
  [ärende](https://issuetracker.google.com/issues/110237303) hos Google om
  filen resources.arsc, som inte kan byggas reproducerbart. Ärendet verkar
  nu ha tilldelats någon, och Google har höjt prioriteten och lagt till det
  på några interna listor över angelägna ärenden. Det finns också en tråd om
  detta på [sändlistan för reproducerbara
  byggen](https://lists.reproducible-builds.org/pipermail/rb-general/2018-June/001027.html).

#### Nyheter från gemenskapen

* [thermatk](https://github.com/thermatk), som länge har bidragit med fria
  avgreningar av appar, har arbetat hårt för att ta fram en version av
  webbläsaren Chromium som byggs från källkod. Projektet har det passande
  namnet [Unobtainium](https://gitlab.com/thermatk/Unobtainium). Det har
  varit en lång resa, men projektet verkar vara klart bortsett från några
  sista detaljer! Det väntar fortfarande på att tas med i F-Droid, men
  utöver Chromium gör projektet det möjligt att ha en WebView-komponent som
  byggs och uppdateras av F-Droid. Projektet välkomnar bidrag!

#### Nya appar

* [Keyboard
  Switcher](https://f-droid.org/packages/com.kunzisoft.keyboard.switcher/)
  av Kunzisoft: Enkelt verktyg för att byta tangentbord med en flytande
  knapp
* [p≡p](https://f-droid.org/packages/security.pEp/): Läs och skriv krypterad
  e-post, mer information finns [här](https://pep.foundation/index.html)
* [PSLab](https://f-droid.org/packages/org.fossasia.pslab/): Pocket Science
  Lab, ett Android-gränssnitt för PSLab-hårdvara
* [Aurora Store](https://f-droid.org/packages/com.dragons.aurora/) av Rahul
  Patel: Hämta APK-filer från Google Play Butik. Aurora Store ger [Yalp
  Store](https://f-droid.org/packages/com.github.yeriomin.yalpstore/) ett
  gränssnitt i Material-stil. Den har beskrivits som ett bättre gränssnitt
  till Play Butik än butikens eget. :-)
* [PaperCraft](https://f-droid.org/packages/pro.rudloff.papercraft/):
  Rymdskjutspel inspirerat av Material Design

#### Uppdaterade appar

Som vanligt finns det fler uppdateringar än vi kan räkna upp här. Några
höjdpunkter är följande:

* En stor uppdatering av
  [DeltaChat](https://f-droid.org/packages/com.b44t.messenger/) till
  [v0.18.0](https://github.com/deltachat/deltachat-android/blob/HEAD/CHANGELOG.md#delta-chat-changelog)
* **[Säkerhetsuppdatering](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/blob/master/Changelog.md)**
  för [Telegram-FOSS](https://f-droid.org/packages/org.telegram.messenger/)
  på grund av många sårbarheter i FFmpeg.
* Platstjänsten [Déjá
  Vu](https://f-droid.org/packages/org.fitchfamily.android.dejavu/) har
  uppdaterats till v1.1.7, vilket rättar en sällsynt krasch.
* [Kontalk](https://f-droid.org/packages/org.kontalk/) uppdaterades till
  [v4.1.5](https://github.com/kontalk/androidclient/blob/HEAD/CHANGELOG.md)
  med stora prestandaförbättringar och rättningar av krascher och andra fel.


#### I nästa TWIF

Nästa vecka väntas den vanliga TWIF-författaren
[Coffee](https://forum.f-droid.org/u/Coffee) vara tillbaka.

Rapportera gärna intressanta uppdateringar som vanligt. Det finns alldeles
för många appuppdateringar för att vi ska kunna hålla reda på alla, så vi
behöver din hjälp med att lyfta fram de intressantaste ändringarna. Vi hör
förstås gärna också om allt som på något sätt rör F-Droid.

Berätta gärna i [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på forumet
eller tagga ditt inlägg med [#fdroid](https://floss.social/tags/fdroid) på
Mastodon. (Nämn även
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) så att det säkert
når vår instans.) Sista tid för nästa TWIF är torsdag 28 juni 2018 kl. 12.00
UTC.

Synpunkter? Prata med oss i #fdroid på [Freenode](https://freenode.net/), i
Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade. Du kan också delta i diskussionen på
[forumet](https://forum.f-droid.org/), skriva till
[@fdroidorg@floss.social](https://floss.social/@fdroidorg) på Mastodon
eller, om du absolut måste, [twittra till
oss](https://twitter.com/fdroidorg).
