---
author: Licaon_Kter
layout: post
title: 'Till och med mitt tangentbord byggs reproducerbart'
---

För nästan exakt två år sedan skrev vi om [varför förtroende för VPN kräver
fri
programvara](https://f-droid.org/2023/03/08/vpn-trust-requires-free-software.html)
och beskrev betydelsen av [reproducerbara
byggen](https://reproducible-builds.org/) i allmänhet, särskilt för
säkerheten i din internetanslutning. Inlägget väckte visst intresse och
ledde till förbättringar av hur F-Droid paketerar reproducerbara byggen.

Förra året blev vi ledsna över att läsa att [proprietära tangentbord
(fortfarande) spionerar på sina
användare](https://f-droid.org/2024/04/25/twif.html#community-news) och
uppmuntrade er att söka bättre tangentbordsappar med fri och öppen
källkod. Tangentbordet är kanske enhetens känsligaste app. Allt du skriver
passerar genom tangentbordsappen, inklusive lösenord och privata
meddelanden. För att enheten ska vara tillförlitlig behöver vi veta att
tangentbordsappen hanterar våra hemligheter med största omsorg. De bästa
begär inte ens internetåtkomst eller någon annan möjlighet att skicka våra
värdefulla tangenttryckningar någon annanstans än dit de är avsedda att gå.

Eftersom vi arbetar för att appar ska vara [reproducerbara när de tas
med](https://f-droid.org/docs/Inclusion_How-To/#reproducible-builds) kan vi
titta på vad F-Droid för närvarande erbjuder i fråga om tangentbord.

Vår [verifieringsserver för F-Droid](https://verification.f-droid.org/)
bygger kontinuerligt om appar och jämför dem med den publicerade
versionen. Det gör att vi kan upptäcka orsaker till att byggen inte blir
deterministiska i alla appar, oavsett om de har konfigurerats för
reproducerbara byggen eller inte.

Vi delar in de tillgängliga tangentbordsapparna efter om och hur deras
byggen har verifierats:

* Reproducerbar – _vi tillhandahåller utvecklarsignerade paket när vi har
  verifierat att de är reproducerbara_
* Verifierad – _vi tillhandahåller paket som vi har signerat och
  verifieringsservern bekräftar att de är reproducerbara_
* Snart verifierad – _vi tillhandahåller våra signerade paket, verifieringen
  misslyckas men vi har bidragit till originalprojekten i hopp om att
  problemen ska lösas, så **kanske** nästa version fungerar_
* Inte verifierad – _vi tillhandahåller våra signerade paket, verifieringen
  misslyckas eller appen är så gammal att chanserna att problemen åtgärdas
  är små_

#### Reproducerbara:

* Latinsk skrift: [Colemak Mod-DH
  Keyboard](https://f-droid.org/packages/io.github.colemakmods.mod_dh/),
  [Fossify Keyboard](https://f-droid.org/packages/org.fossify.keyboard/),
  [HeliBoard](https://f-droid.org/packages/helium314.keyboard/)
* Asiatisk skrift:
  [Fcitx5](https://f-droid.org/packages/org.fcitx.fcitx5.android/) och
  [insticksmoduler](https://search.f-droid.org/?q=org.fcitx.fcitx5.android.plugin),
  [Kuaizi
  IME](https://f-droid.org/packages/org.crazydan.studio.app.ime.kuaizi/),
  [Sithakuru](https://f-droid.org/packages/sithakuru.sinhala.keyboard/)
* Särskild layout:
  [FlickBoard](https://f-droid.org/packages/se.nullable.flickboard/),
  [Thumb-Key](https://f-droid.org/packages/com.dessalines.thumbkey/),
  [Traditional T9](https://f-droid.org/packages/io.github.sspanak.tt9/)
* Röstinmatning:
  [Sayboard](https://f-droid.org/packages/com.elishaazaria.sayboard/)
* Övrigt: [KryptEY](https://f-droid.org/packages/com.amnesica.kryptey/)

#### Verifierade:

* Latinsk skrift: [Brailliac: Braille
  Keyboard](https://f-droid.org/packages/com.lukeneedham.braillekeyboard/),
  [DroidTR IME](https://f-droid.org/packages/org.droidtr.keyboard/),
  [Irregular Expressions](https://f-droid.org/packages/mf.asciitext.lite/),
  [Key Mapper GUI
  Keyboard](https://f-droid.org/packages/io.github.sds100.keymapper.inputmethod.latin/),
  [Simple
  Keyboard](https://f-droid.org/packages/rkr.simplekeyboard.inputmethod/),
  [Unexpected Keyboard](https://f-droid.org/packages/juloo.keyboard2/)
* Asiatisk skrift: [Guileless
  Bopomofo](https://f-droid.org/packages/org.ghostsinthelab.apps.guilelessbopomofo/),
  [Stroke Input Method
  (筆畫輸入法)](https://f-droid.org/packages/io.github.yawnoc.strokeinput/)
* Röstinmatning:
  [Kõnele](https://f-droid.org/packages/ee.ioc.phon.android.speak/),
  [Whisper](https://f-droid.org/packages/org.woheller69.whisper/)
* Övrigt:
  [FutharkBoard](https://f-droid.org/packages/de.drmaxnix.futharkboard/)

#### Snart verifierade:

* Latinsk skrift: [8Vim](https://f-droid.org/packages/inc.flide.vi8/),
  [FlorisBoard](https://f-droid.org/packages/dev.patrickgold.florisboard/)
* Asiatisk skrift: [Indic
  Keyboard](https://f-droid.org/packages/org.smc.inputmethod.indic/),
  [Trime](https://f-droid.org/packages/com.osfans.trime/)

#### Inte verifierade:

* Latinsk skrift:
  [AnySoftKeyboard](https://f-droid.org/packages/com.menny.android.anysoftkeyboard/)
  och [insticksmoduler](https://search.f-droid.org/?q=AnySoftKeyboard),
  [Hacker's
  Keyboard](https://f-droid.org/packages/org.pocketworkstation.pckeyboard/)
* Övrigt: [KeePassDX - FOSS Password
  Safe](https://f-droid.org/packages/com.kunzisoft.keepass.libre/)

#### För gamla för att ens kunna kontrolleras:

* [Changjie Input
  Method](https://f-droid.org/packages/com.linkomnia.android.Changjie/),
  [Dasher](https://f-droid.org/packages/dasher.android/), [Mozc for
  Android](https://f-droid.org/packages/org.mozc.android.inputmethod.japanese/),
  [Sophia
  Keyboard](https://f-droid.org/packages/com.htruong.inputmethod.latin/)

En intressant lista! Det verkar som om vi erbjuder ett stort urval av
inmatningsappar som förhoppningsvis inte bara täcker dina skrivbehov utan
också låter dig skriva med en app vars bygge har verifierats som
reproducerbart.

Det här arbetet fick stöd av era donationer och av
[NLnet](https://nlnet.nl/project/Reproducible-F-Droid/). Besök gärna vår
[donationssida](https://f-droid.org/donate/) och bidra med det du kan för
att stödja F-Droid.
