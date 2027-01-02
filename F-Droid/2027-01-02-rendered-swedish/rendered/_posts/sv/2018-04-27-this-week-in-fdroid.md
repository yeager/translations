---
author: Coffee
authorWebsite: https://forum.f-droid.org/u/coffee
layout: post
title: 'Den här veckan i F-Droid'
---

Hej allihop! Det här är ett litet experiment som kom till när [Matrix
Project](https://matrix.org/) startade sin egen
[TWIM](https://matrix.org/blog/2018/04/20/this-week-in-matrix-2018-04-20/)
(This Week In Matrix), som i sin tur stal idén från
[TWIR](https://this-week-in-rust.org/) (This Week In Rust). Därför ger vi er
nu det första försöket med TWIF!

[F-Droid](https://f-droid.org/) är en installerbar
[katalog](https://f-droid.org/packages/) med
[FOSS](https://en.wikipedia.org/wiki/Free_and_open-source_software) (fri
programvara med öppen källkod) för Android. Med
[klienten](https://f-droid.org/packages/org.fdroid.fdroid/) kan du enkelt
bläddra bland appar, installera dem och hålla reda på uppdateringar på din
enhet. Här listar vi viktiga händelser i och kring F-Droid under den gångna
veckan.

#### Vad händer i F-Droid?

* Om du ser ”error getting index file” kan du tillfälligt byta till det
  gamla indexformatet i inställningarna för att komma runt
  problemet. Felrättningen för de felaktiga appnamnen gjorde att
  indexgenereringen gick sönder. Ursäkta!
* På tal om det har det varit problem med att vissa appnamn visas på
  arabiska. Problemet bör rättas i androguard (se nedan).
* Appen [F-Droid](https://f-droid.org/packages/org.fdroid.fdroid/) fick två
  nya uppdateringar den här veckan. Version 1.2.2 rättar ett kritiskt fel på
  äldre Android-telefoner där appen omedelbart kraschade och startade om i
  en loop. Den verkar vara stabil hittills.
* Under tiden har nästa alfaversion (v1.3-alpha0) taggats och bör ha byggts
  när du läser detta. Den lägsta Android-API-nivån, minSdk, har höjts till
  14 (Android 4.0, även kallat Ice Cream Sandwich), vilket möjliggör en hel
  del nytt och bör göra underhållet enklare.

  Det blir troligen fler instabila alfaversioner av v1.3 eftersom många bibliotek har uppdaterats, så testa gärna! Uppgradera bara om du verkligen är beredd att använda en alfaversion.
* CiaranG lade androguard på byggservern, vilket förhoppningsvis äntligen löser [admin#65](https://gitlab.com/fdroid/admin/issues/65). Det innebär att användare av Privileged Extension äntligen kan låta inställningen Okända källor vara avstängd. Det bör också rätta visningen av arabiska namn och tomma namn.
* Bidraget på 22 000 dollar för översättningsarbetsflödet har bekräftats officiellt. Det omfattar även en del webbutveckling. Arbetet väntas ske i juni.
* [Liberapay](https://liberapay.com/): [Teamet F-Droid Data](https://liberapay.com/F-Droid-Data) får för närvarande 61,05 € i veckan från 144 givare och är det femte största teamet på Liberapay. Hjälp oss tillbaka till tredje plats!
* Om du inte redan märkt det skapade **Bubu** F-Droid-konton på Mastodon ([@fdroidorg](https://floss.social/@fdroidorg)) och Twitter ([@fdroidorg](https://twitter.com/fdroidorg)). Vi är överraskade och glada över att vårt Mastodon-konto har visat sig vara mycket populärare än vårt Twitter-konto! Allt speglas automatiskt mellan kontona, och Bubu har gjort ett bra jobb med att lägga ut regelbundna uppdateringar och svara på frågor.

#### Andra nyheter

* Ett av GSoC-projekten hos [Matrix](https://matrix.org/) bygger ett
  alternativ till push-meddelanden via
  [GCM](https://en.wikipedia.org/wiki/Google_Cloud_Messaging) för
  Matrix. Det kommer direkt att gynna F-Droid-versionen av
  [Riot.im](https://f-droid.org/packages/im.vector.alpha/)!
* **_hc**s arbete med finansiering från [Guardian Project
  Viento](https://guardianproject.info/wind/) går mot sitt slut, med kanske
  en eller två veckor kvar.

#### Nya appar

Inga nya appar tillkom den här veckan.

#### Uppdaterade appar

* [Ring](https://f-droid.org/packages/cx.ring/) är äntligen uppdaterat igen
  på F-Droid! (Och förhoppningsvis hamnar det inte lika långt efter igen.)
  Vi var tvungna att sluta ta emot uppdateringar eftersom Ring införde den
  proprietära push-tjänsten
  [GCM](https://en.wikipedia.org/wiki/Google_Cloud_Messaging). Den gjordes
  snart valfri, men ingen hade tid att uppdatera byggreceptet. (Förrän nu.)
* [Telegram](https://f-droid.org/packages/org.telegram.messenger/): Ryssland
  ogillar att inte kunna spionera på människor och har försökt blockera
  Telegram. Den kommande versionen av Telegram-FOSS har bättre möjligheter
  att ansluta trots de ryska blockeringarna. Behöver du den redan nu kan du
  installera betaversionen härifrån:
  https://github.com/Telegram-FOSS-Team/Telegram-FOSS/releases/tag/v4.6b
* [Yalp Store](https://f-droid.org/packages/com.github.yeriomin.yalpstore/):
  Det finns en uppdatering som rättar ett problem som gjorde att Yalp Store
  inte kunde hitta några appuppdateringar.
* **Övrigt**: Uppdateringar av
  [Conversations](https://f-droid.org/packages/eu.siacs.conversations/),
  [Nextcloud Talk](https://f-droid.org/packages/com.nextcloud.talk2/),
  [Telegram](https://f-droid.org/packages/org.telegram.messenger/), [Duck
  Duck Go](https://f-droid.org/packages/se.johanhil.duckduckgo/), [Firefox
  Klar](https://f-droid.org/packages/org.mozilla.klar/),
  [Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/) 1.6.1,
  [Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/) 1.8.6,
  [BRouter](https://f-droid.org/packages/btools.routingapp/) 1.4.11,
  [Nextcloud](https://f-droid.org/packages/com.nextcloud.client/) 3.1.0 och
  många fler!

#### Arkiverade appar

* [Eleven](https://gitlab.com/ymber/Eleven) flyttades till arkivet eftersom
  den inte underhålls och enligt appens upphovsperson mer eller mindre är
  trasig.

#### I nästa TWIF

Blir det ett nytt nummer av TWIF? Det är upp till dig, kära läsare! Vi
hoppas kunna publicera ett nytt TWIF varje fredag, men vi klarar det inte
utan din hjälp. Om du arbetar med något som rör F-Droid, vill berätta om din
app som uppdateras eller nyligen tagits med i F-Droid, eller har nyheter om
F-Droid, hör av dig!

Prata med oss i #fdroid på [Freenode](https://freenode.net/), i Matrix via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller via [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Gå med
på [forumet](https://forum.f-droid.org/). [Skriv till oss på
Mastodon](https://floss.social/@fdroidorg) eller, om du absolut måste,
[twittra till oss](https://twitter.com/fdroidorg).

