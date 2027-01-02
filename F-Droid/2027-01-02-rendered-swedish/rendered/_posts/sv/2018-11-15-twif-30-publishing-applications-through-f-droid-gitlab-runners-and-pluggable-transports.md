---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 30
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_updated_apps: 64
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 30: Publicera appar via F-Droid, GitLab-köragent och utbytbara transporter'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om publicering av appar via F-Droid, privata GitLab-köragenter, utbytbara transportmekanismer och F-Droids Matrix-server som nu är i drift. Det finns 7 nya och **{{ page.number_of_updated_apps }}** uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Publicera appar via F-Droid

Om du funderar på att lägga till en app i F-Droid har
**[David](http://www.boddie.org.uk/david/www-repo/)** skrivit om [sina
erfarenheter av att lägga till en av sina appar i
F-Droid](http://www.boddie.org.uk/david/www-repo/Personal/Updates/2018/2018-11-11.html).
Där finns länkar till den dokumentation som behövs och en bra bild av vad du
kan förvänta dig.

> ”Sammanfattningsvis var det lättare än jag hade föreställt mig att publicera en app i F-Droids katalog. Processen gick smidigt och folk var vänliga och hjälpsamma. Om du skriver egna fria program för Android uppmuntrar jag dig att publicera dem via F-Droid och skicka in deras metadata själv så att publiceringen går så snabbt och enkelt som möjligt.”

Läs [Publicera appar via
F-Droid](http://www.boddie.org.uk/david/www-repo/Personal/Updates/2018/2018-11-11.html)

#### Privata GitLab-köragenter

Nu körs hela vår byggservermiljö på en av [GCC Compile
Farms](https://cfarm.tetaneutral.net)
servrar. **[@\_hc](https://forum.f-droid.org/u/hans)** har konfigurerat den
som en GitLab-köragent, så nu går det att göra fullständiga byggen för
[sammanslagningsförfrågningar till
fdroiddata](https://gitlab.com/fdroid/fdroiddata). I detta ingår också att
använda maskininlärning i form av
[LibScout](https://github.com/reddr/libscout) för att söka efter spårare i
den färdiga APK-filen. Se
[fdroiddata!3936](https://gitlab.com/fdroid/fdroiddata/merge_requests/3936)
för ett exempel.

Det svåra är att användaren som skickade in
[sammanslagningsförfrågan](https://gitlab.com/help/user/project/merge_requests/index.md)
måste registrera köragenten för att den ska köra på användarens
förfrågningar. Se [admin#106](https://gitlab.com/fdroid/admin/issues/106)
för information om hur du själv får tillgång.

#### Utbytbara transportmekanismer (Pluggable Transports)

[Guardian Project](https://guardianproject.info) har fått bidrag för att
arbeta med att integrera utbytbara transportmekanismer (”Pluggable
Transports”) i tre appar. Tanken är att möjliggöra kringgående av censur
genom att låta trafiken likna något vanligt och ofarligt, till exempel
WebRTC-trafik.

Prototyper för Wikimedia och F-Droid kommer troligen att ingå, och
**[@uniq](https://chaos.social/@uniq)** kommer att göra merparten av
arbetet. Det blir förmodligen svårt att integrera detta i de officiella
F-Droid-utgåvorna, så bidraget kommer sannolikt att resultera i fungerande
prototyper som den som vill kan använda.

#### F-Droids Matrix-server är i drift

[Matrix](https://matrix.org)-servern som vi [skrev om förra veckan]({%
post_url 2018-11-10-twif-29-new-matrix-server-and-mirror-testers-wanted
%}#f-droid-matrix-server) är i drift! Våra Matrix-rum finns därför nu på
”[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)” och
”[#fdroid-dev:f-droid.org](https://matrix.to/#/#fdroid-dev:f-droid.org)”!

Registreringen är begränsad till F-Droid-bidragsgivare. Om du tillhör
F-Droids kärnbidragsgivare och vill ha ett konto kan du be
**[Mathijs](https://forum.f-droid.org/u/mvgorcum)** eller
**[@nicoalt](https://forum.f-droid.org/u/nicoalt)** att skapa ett åt
dig. Resursförbrukningen är för närvarande låg och vi vill hålla den så. Gå
därför inte med i några andra offentliga rum än dem vi kommit överens om i
förväg. (Det här är ingen Matrix-server för privat bruk.) Det går däremot
bra att öppna interna diskussionsrum och enskilda chattar.

#### Smått och gott

* Minst fyra F-Droid-bidragsgivare kommer att åka till 35C3.
* **[@\_hc](https://forum.f-droid.org/u/hans)** kommer att tala på 35C3 om
  bland annat F-Droid swap i föredraget ”Wind: Off-Grid Services for
  Everyday People”.
* Det blev en del rabalder när [vissa Simple Mobile Tools-appar började
  kosta
  pengar](https://medium.com/@tibbi/some-simple-mobile-tools-apps-are-becoming-paid-d053268f0fb2)
  **(medium.com)**. [Det verkar dock inte vara så
  illa](https://github.com/SimpleMobileTools/Simple-Gallery/issues/1074#issue-379411177).

#### Nya appar

* **[DarkCroc
  Theme](https://f-droid.org/packages/de.spiritcroc.darkcroc.substratum/)**:
  Ett mörkt Substratum-tema för Android 9 och senare.
* **[Default Dark
  Theme](https://f-droid.org/packages/de.spiritcroc.defaultdarktheme_oms/)**:
  Ett mörkt Substratum-tema för Android 7 och 8.
* **[BeamControl for Smart
  Interface](https://f-droid.org/packages/eu.halaser.beamctrl/)**: App för
  styrning och aviseringar för smarta fabriker och industri 4.0.
* **[Bits & Bäume
  2018](https://f-droid.org/packages/info.metadude.android.bitsundbaeume.schedule/)**:
  Programmet för ”Bits & Bäume”, en tysk konferens om digitalisering och
  hållbarhet helgen den 17–18 november.
* **[SimpleEmail](https://f-droid.org/packages/org.dystopia.email/)**: Enkel
  och minimalistisk e-postapp.
* **[Android XMRig
  Miner](https://f-droid.org/packages/org.elijaxapps.androidxmrigminer/)**:
  Utvinn kryptovaluta med XMRig Miner på din smarttelefon.
* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)**: En
  alternativ klient för att bläddra i F-Droids förråd.

#### Uppdaterade appar

Många mycket små ändringar den här veckan, med totalt **{{
page.number_of_updated_apps }}** uppdateringar. Här är några av
höjdpunkterna.

* **[FairEmail](https://f-droid.org/packages/eu.faircode.email/)**
  uppdaterades från 1.143 till 1.153. Nu finns en avancerad inställning för
  att tillåta redigering av avsändaradressen, borttagning i flera avsnitt,
  den nya leverantören ”dismail.de”, tvåspaltsvy i liggande läge,
  förbättrade rutor för snabbinställningar, färglagda aviseringar (Android 8
  och senare), många färgändringar och flera andra förbättringar av
  gränssnittet och användarupplevelsen. **Observera att du måste konfigurera
  dina konton på nytt efter uppdateringen.**

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**,
  Mastodon-klienten, släppte version 1.20.0 med möjlighet att använda
  direktmeddelandenas tidslinje även på servrar med versioner före 2.6,
  visning av vilka som delat vidare eller favoritmarkerat ett inlägg,
  webbadressförhandsvisningar i inlägg med direktuppspelning av videor samt
  flera andra förbättringar, ändringar och felrättningar.

* **[MemeTastic](https://f-droid.org/packages/io.github.gsantner.memetastic/)**,
  en app för att skapa memer, även kallade bildmakron, uppdaterades från
  1.4.5 till 1.5.0. Appen återgår till sina rötter med ett fåtal mallar i
  projektet och fokuserar på mallar som användaren lägger till i en lokal
  mapp. Internetbehörigheten har tagits bort och internetåtkomsten har
  stängts av helt. Appen hämtar inte längre mallar från MemeTastic-arkivet.

* **[Markor](https://f-droid.org/packages/net.gsantner.markor/)**, en
  fullfjädrad [Markdown](https://commonmark.org)-redigerare, släppte version
  1.4.0 med en ny färgväljare och färgteman för redigeraren. Se hela
  ändringslistan i [blogginlägget om
  utgåvan](https://gsantner.net/blog/2018/11/12/markor-release-v1.4.html).

* **[Open
  Contacts](https://f-droid.org/packages/opencontacts.open.com.opencontacts/)**,
  en integritetsvänlig kontaktlista som andra appar inte kan läsa,
  uppdaterades från 5.0 till 6.0. Kontaktnamnen visas nu med något fetare
  stil. Kontaktvyn har nu en struktur som liknar samtalsloggens, med
  åtgärder på vardera sidan om kontakten. Samtalsloggen uppdaterar nu
  kontaktnamnen så snart en kontakt läggs till, även för befintliga samtal.

* **[The Light](https://f-droid.org/packages/org.hlwd.bible/)** släppte
  version 3.5, nu också på portugisiska, med den portugisiska
  bibelöversättningen Almeida Corrigida Fiel.

* **[Wrong PIN
  Shutdown](https://f-droid.org/packages/org.nuntius35.wrongpinshutdown/)**
  uppdaterades till version 7 med en rättning för enheter med
  fingeravtrycksläsare. När telefonen låstes upp med fingeravtryck
  nollställdes tidigare inte räknaren för felaktiga PIN-koder. Det är nu
  rättat. Observera att försök att låsa upp telefonen med fel fingeravtryck
  inte registreras.

* **[Trackbook](https://f-droid.org/packages/org.y20k.trackbook/)**, en
  enkel GPS-loggare med karta, uppdaterades från 1.1.11 till 1.1.13 med en
  rättning för en krasch och bättre positionsbestämning när en spårning
  startar.

* **[Manyverse](https://f-droid.org/packages/se.manyver/)** uppdaterades
  från 0.1810.24-beta till 0.1811.12-beta. Uppdateringen rättar [en
  krasch](https://gitlab.com/staltz/manyverse/issues/260) och förbättrar
  utseendet på startskärmen.

  Om du är intresserad av Scuttlebutt, det sociala nätverket bakom appen som fungerar utan ständig internetanslutning, har appens skapare skrivit [en bra essä om det](https://staltz.com/early-days-in-the-manyverse.html). Den är föredömligt ärlig om nätverkets stora användningssvårigheter och föreslår också möjliga lösningar. (Tack till [switching.social](https://mastodon.at/users/switchingsocial/statuses/100933499495662465).)

#### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till {{
page.mastodonAccount }} och kom ihåg att tagga med {{ page.twifTag }}. Du
kan också använda {{ page.twifThread }} på forumet. Sista tid för nästa TWIF
är **torsdag** kl. 12.00 UTC.

Allmänna synpunkter kan också skickas via Mastodon. Vill du prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via {{ page.matrixRoom }} eller på [Telegram]({{ page.telegramRoom }}). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet]({{ page.forum }})**.
