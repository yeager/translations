---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 27
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:matrix.org](https://matrix.to/#/#fdroid:matrix.org)'
number_of_updated_apps: 32
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 27 – nya servrar och första alfaversionen av F-Droid 1.5'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret finns två nya kraftfulla servrar, den första alfaversionen av F-Droid 1.5, rensning av metadata och automatisk installation av byggservern. Portugisiska domstolar går emot Google och F-Droid bekräftas vara fritt från skadlig programvara. Det finns 4 nya och {{ page.number_of_updated_apps }} uppdaterade appar.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Två nya servrar från GCC Compile Farm Project

Stort tack till [GCC Compile Farm Project](https://cfarm.tetaneutral.net),
som har ordnat två fysiska servrar åt F-Droid. Var och en har 16 kärnor, 145
GB RAM och 2,6 TB lagringsutrymme. Det är faktiskt gamla Facebook-maskiner,
men specifikationerna är fortfarande imponerande! Detta är _utöver_
[F-Droid-spegeln från Tetaneutral]({% post_url
2018-10-12-twif-25-tor-browser-matrix-room-enhancements-and-mirror-beta-testing
%}#beta-mirror-up-for-testing).

_GCC Compile Farm Project_ hjälper utvecklare av fri programvara att få
tillgång till resurser. Projektets hanteringssystem finns hos
[Tetaneutral](https://tetaneutral.net), och själva maskinerna finns hos
olika organisationer världen över. De här två maskinerna kommer att finnas
hos [Oregon State University Open Source Lab](https://osuosl.org) (OSUOSL).

Till dig som ska arbeta med dem. Kom ihåg att maskinerna har fysiska
hårddiskar utan RAID. Lagra bara innehåll som kan återskapas, eftersom
hårddiskarna kan gå sönder.

#### Första alfaversionen av F-Droid-klienten 1.5 har släppts

F-Droid-klienten 1.5-alpha0 har släppts med en ny funktion för ROM:ar. Det
finns nu [ett sätt att förinstallera F-Droid med ytterligare
förråd](https://gitlab.com/fdroid/fdroidclient/merge_requests/705). Förråden
kan bara läggas till och kan inte åsidosätta huvudförråden på
f-droid.org. Användaren kan också inaktivera och radera dem, så detta gäller
bara den första konfigurationen.

Lineage skulle till exempel kunna tillhandahålla en avbildning med en vanlig
F-Droid-APK förinstallerad och förkonfigurerad med ett visst
förråd. Detsamma gäller Replicant, Fairphone och andra. Funktionen
utformades tillsammans med Emteria, som gjorde merparten av implementationen
med betydande bidrag från F-Droid-utvecklare.

#### Rensning av F-Droids metadata

**[@Izzy](https://forum.f-droid.org/u/izzy)** har arbetat hårt bakom kulisserna med det otacksamma rutinarbete som ingen annan vill göra. I [den här omgången](https://gitlab.com/fdroid/fdroiddata/issues/1414) tar han bort alla webbplatslänkar som bara pekar på källkoden.

Om du följer länken ”Webbplats” från en apps beskrivningssida bör den leda
till en riktig webbplats. Annars bör länken saknas. Våra metadata är fulla
av fall där webbplatsen länkar till källkoden och antingen duplicerar länken
”Källkod” direkt eller leder till något snarlikt, till exempel
README-filen. Arbetet rättar detta och gör länkningen enhetlig, vilket ger
en smidigare upplevelse.

#### Framsteg med automatisk installation av byggservern

Den här veckan skapade vi det nya projektet
[fdroid-bootstrap-buildserver](https://gitlab.com/fdroid/fdroid-bootstrap-buildserver)
på GitLab. Projektet innehåller
[Ansible](https://en.wikipedia.org/wiki/Ansible_%28software%29)-skriptet som
sätter upp och konfigurerar en byggserver helt automatiskt. Det har redan
satt upp två byggservrar. När skriptet kan göra allt, vilket snart är
fallet, kan hela byggservermiljön, inklusive värd och gäst, återskapas vid
behov och därför kan tas bort när den inte används. Det är ett stort steg
för oss, särskilt tillsammans med nyheterna ovan.

#### Portugisiska domstolar dömer mot Google till Aptoides fördel

Aptoide är en alternativ appbutik. Det var för övrigt den app som
F-Droid-appen ursprungligen byggde vidare på. Tydligen har Google på distans
tagit bort eller dolt Aptoides appbutik på över 2,2 miljoner enheter under
de senaste 60 dagarna.

Lyckligtvis har portugisiska domstolar beslutat att Google måste sluta med
det. Ärendet är inte slut där, eftersom Aptoide också tänker begära
ersättning för skadorna. Läs hela artikeln
[här](https://www.prnewswire.com/news-releases/aptoide-eu-national-court-rules-against-google-in-anti-trust-process-821883497.html).

#### Oberoende akademisk bekräftelse på att F-Droid är fritt från skadlig programvara

Vi fick just veta detta, trots att studien faktiskt genomfördes 2017. Vi har
nu ännu en oberoende akademisk bekräftelse på att inga skadliga program har
hittats i F-Droid. Hämta studiens resultat [här
(PDF)](https://nsl.cs.waseda.ac.jp/wp-content/uploads/2018/04/submitted_wama2017.pdf).

#### Nya appar

* **[Hide ”running in the background”
  Notification](https://f-droid.org/packages/com.iboalali.sysnotifsnooze/)**:
  Dölj den irriterande aviseringen om att en app körs i bakgrunden.
* **[lWS](https://f-droid.org/packages/net.basov.lws.fdroid/)**: Lättviktig
  webbserver (lws).
* **[lWS QR](https://f-droid.org/packages/net.basov.lws.qr.fdroid/)**:
  Insticksmodul för QR-kodsgenerering i den lättviktiga webbservern (lws
  qr).
* **[Weather
  Forecast](https://f-droid.org/packages/uk.org.boddie.android.weatherforecast/)**:
  Visa väderprognoser från yr.no.

#### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.major }} Fler uppdateringar av Simple Mobile Tools. Den här gången
  har
  **[Calculator](https://f-droid.org/packages/com.simplemobiletools.calculator/)**,
  **[Music
  Player](https://f-droid.org/packages/com.simplemobiletools.musicplayer/)**
  och **[Notes](https://f-droid.org/packages/com.simplemobiletools.notes/)**
  uppdaterats till huvudversion 5. Återigen höjs lägsta Android-version från
  4.1 till 5.0 och G+-knappen ersätts med Reddit.

* **[Periodical](https://f-droid.org/packages/de.arnowelzel.android.periodical/)**
  uppdaterades från 1.16 till 1.18 med uppdaterade översättningar från
  Crowdin. Språkkoderna har också återställts till sina allmänna former för
  att undvika att översättningar saknas när en regional språkinställning
  används.

* {{ page.major }}
  **[Zapp](https://f-droid.org/packages/de.christinecoenen.code.zapp/)**
  släppte version 2.0.0 med bakgrundsuppspelning av ”Mediathek”-videor,
  automatisk paus när en annan app spelar ljud eller under telefonsamtal, en
  widget för låsskärmen och en förloppsindikator som bara visas när videon
  verkligen stannar. Lägsta Android-version höjdes från 4.4 till 5.0.

* **[AntennaPod](https://f-droid.org/packages/de.danoeh.antennapod/)**
  uppdaterades från 1.6.5 till 1.7.0 med nya ExoPlayer, en rättning för att
  hoppa framåt via Bluetooth, omarbetade inställningar och sökning,
  förbättrade aviseringar, separata vyer för flödesinformation och
  inställningar, sortering av kön med slumpmässig eller smart blandning, ett
  helt svart AMOLED-tema, bättre tolkning av flöden och en rättning som
  hindrar Android Oreo från att avsluta appen.

* {{ page.major }}
  **[AFWall+](https://f-droid.org/packages/dev.ukanth.ufirewall/)** släppte
  version 3.0.0 med bättre stöd för Android Nougat, Oreo och Pie, en
  snabbinställningsruta för att slå på och av brandväggen, adaptiva ikoner,
  en aviseringskanal, kompatibilitet med Magisk 17.x, bättre hantering av
  bakgrundsprocesser samt uppdaterade bibliotek, översättningar och
  felrättningar. Lägsta Android-version höjdes från 4.0.3 till 5.0.

* **[SQRL - Main](https://f-droid.org/packages/org.ea.sqrl/)** uppdaterades
  till version 0.11.0 med hantering av skärmrotation, manuellt språkval och
  stöd för funktionen x=n. Tre nya språk finns: franska, japanska och
  spanska.

* **[Your local
  weather](https://f-droid.org/packages/org.thosp.yourlocalweather/)**
  uppdaterades från 4.2.6 till 4.3.1 med omskrivna bakgrundstjänster för
  snabbare och jämnare uppdateringar, visning av vindriktning i aktuellt
  väder och prognos samt ett alternativ för tidsformat.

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
