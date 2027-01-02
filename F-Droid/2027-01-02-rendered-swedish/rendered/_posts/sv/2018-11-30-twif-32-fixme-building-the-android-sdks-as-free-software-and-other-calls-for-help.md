---
author: Coffee
authorWebsite: https://open.source.coffee
edition: 32
fdroid: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #0d47a1; font-style: normal; font-weight: bold;">F-Droid</em>'
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: orange; font-style: normal; font-weight: bold;">Featured</em>'
featuredv1: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
forum: https://forum.f-droid.org
layout: post
major: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.1ex; border-style: solid; border-width: medium; border-radius: 1em; color: #8ab000; font-style: normal; font-weight: bold;">Major</em>'
mastodonAccount: '**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)**'
matrixRoom: '[#fdroid:f-droid.org](https://matrix.to/#/#fdroid:f-droid.org)'
number_of_added_apps: 8
number_of_updated_apps: 67
telegramRoom: https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA
title: 'TWIF 32: Bygga Android-SDK som fri programvara och andra upprop om hjälp'
twifTag: '**[#TWIF](https://floss.social/tags/twif)**'
twifThread: '[TWIF submission thread](https://forum.f-droid.org/t/twif-submission-thread)'
---

Den här veckan i F-Droid {{ page.edition }}, vecka {{ page.date | date: "%V, %G" }} <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret skriver vi om att bygga Android-SDK som fri programvara,
F-Droids byggservercontainer, en F-Droid-artikel i tidningen c’t, Repomaker
som Flatpak och TWIF:s upprop om hjälp. Det finns **{{
page.number_of_added_apps }}** nya och **{{ page.number_of_updated_apps }}**
uppdaterade appar.

<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

### Att bygga Android-SDK som fri programvara

Det finns en märklig egenhet med Android SDK. Källkoden är fri programvara
under licensen [Apache-2.0](https://spdx.org/licenses/Apache-2.0.html), men
binärfilerna som Google distribuerar är det inte och medför till och med
betydande begränsningar för appar som byggs med dem. Lyckligtvis leder
[@beuc](https://gitlab.com/beuc) arbetet med att ta fram [fria
binärfiler](http://android-rebuilds.beuc.net/) för Android SDK.

Det här arbetet behöver verkligen hjälp, och
**[@\_hc](https://forum.f-droid.org/u/hans)** har föreslagit att en del av
F-Droids resurser avsätts för ändamålet. Mer hjälp behövs fortfarande, så
han har också publicerat ett [upprop om
hjälp](https://forum.f-droid.org/t/call-for-help-making-free-software-builds-of-the-android-sdk/4685)
på forumet. Titta gärna där för att se om du kan bidra med något.

### F-Droids byggservercontainer

**[@Bubu](https://forum.f-droid.org/u/Bubu)** har arbetat med en Docker-container för byggservern som kan utföra alla F-Droids byggen. Apputvecklare ska kunna köra den lokalt och testa sina appar mot den. Hittills ser den ut att bli lite över 7 GB, vilket är betydligt bättre än VM-avbildningen på över 30 GB. Det som ännu saknas är möjligheten att vid behov hämta de NDK-versioner som saknas.

### F-Droid-artikel i tidningen c’t

Vår egen **[@Izzy](https://forum.f-droid.org/u/izzy)** skriver en serie i
tre delar för den tyska datortidningen **c’t**. Första delen kom just ut och
du kan få en förhandstitt
[här](https://www.heise.de/select/ct/2018/25/1543822872822459), eller köpa
**c’t** nummer 25 i din lokala tidningsbutik.

### Repomaker som Flatpak

**[@nicoalt](https://forum.f-droid.org/u/nicoalt)** gör goda framsteg med att paketera [Repomaker]({{ site.baseurl }}/repomaker/) som Flatpak. Det är ännu inte klart, men han är nära. Vi är också glada att kunna berätta att vårt upprop om hjälp på Mastodon fick bra gensvar och att **[@Persival](https://gitlab.com/Persival)** nu arbetar löpande med Flatpak-paketet!

### TWIF behöver hjälp

Till sist har jag själv fått mycket mindre ledig tid på grund av ett nytt
jobb. Det påverkar {{ page.twifTag }}, som från och med nu måste skrivas på
hälften så lång tid. Jag lade ut ett [upprop om
hjälp](https://forum.f-droid.org/t/twif-needs-your-help/4658) på forumet och
på Mastodon, och jag tycker det är fint att
**[@vanitasvitae](https://gitlab.com/vanitasvitae)** har tagit sig an
uppgiften och lägger till saknade ändringsloggar i
[metadata](https://gitlab.com/fdroid/fdroiddata), till exempel
[här](https://gitlab.com/fdroid/fdroiddata/merge_requests/4004) och
[här](https://gitlab.com/fdroid/fdroiddata/merge_requests/4005). Det kom
också några bra bidrag till {{ page.twifThread }}.

Vi behöver ändå fortsatt hjälp! Titta gärna i
[forumtråden](https://forum.f-droid.org/t/twif-needs-your-help/4658), skicka
in tips eller, ännu bättre, färdiga nyhetsinslag. Jag söker också någon som
vill skriva minst ett TWIF-nummer i månaden.

### Nya appar

* **[Frost for
  Facebook](https://f-droid.org/packages/com.pitchedapps.frost/)** är ett
  fullfungerande webbskal med många unika och inbyggda funktioner:
  * Interaktioner för flera användare
  * Bättre multitasking
  * Kontextmedvetenhet
  * Material Design
  * Komplett temamotor
  * Helt öppen
  * Rättar småsaker

* **[Arch
  packages](https://f-droid.org/packages/com.rascarlo.arch.packages/)** är
  en app för att bläddra bland Arch Linux-paket som använder det officiella
  API:et för att bläddra i förråden.

* Ytterligare en Pro-version av **Simple Mobile Tools** kommer nu till
  F-Droid, **[Simple Calendar
  Pro](https://f-droid.org/packages/com.simplemobiletools.calendar.pro/)**.
  Se [den här
  forumtråden](https://forum.f-droid.org/t/simple-mobile-tool-are-becoming-paid/4553)
  för bakgrunden.

* **[PiGrid Companion](https://f-droid.org/packages/de.blocklink.pigrid/)**:
  Följeapp för Gridcoins stakebox.

* **[Yaacc](https://f-droid.org/packages/de.yaacc/)**: UPnP-klient och
  -server.

* **[Open In
  WhatsApp](https://f-droid.org/packages/io.github.subhamtyagi.openinwhatsapp/)**:
  Öppna en chatt i WhatsApp.

* **[FiSSH](https://f-droid.org/packages/science.iodev.fissh/)**:
  SSH-autentisering via fingeravtrycksavläsning över nätverket
  (SSL-socketar). Appen lagrar lösenfrasen för din SSH-nyckel och skickar
  den säkert till din dator via det lokala nätverket när ett behörigt
  fingeravtryck registreras. På datorn behöver du köra den tillhörande
  [skrivbordsappen](https://git.iodev.science/ioan/FiSSH-Desktop).

* **[Firefly III
  Mobile](https://f-droid.org/packages/xyz.hisname.fireflyiii/)**:
  Inofficiell mobilklient för Firefly III, ett ekonomihanteringssystem som
  du själv kan drifta. För att använda appen måste du först sätta upp en
  [instans av Firefly III](https://firefly-iii.org/).

### Uppdaterade appar

Totalt uppdaterades **{{ page.number_of_updated_apps }}** appar den här
veckan. Här är höjdpunkterna:

* {{ page.major }}
  **[Tusky](https://f-droid.org/packages/com.keylesspalace.tusky/)**, en
  Mastodon-klient, fick en stor
  [uppdatering](https://github.com/tuskyapp/Tusky/releases) till
  4.0. Inställningarna har gjorts om, medievyn har byggts om med stöd för
  att dela mediefiler och kopiera deras länkar, långa inlägg kan fällas ihop
  och videor kan delas till Tusky. Uppdateringen [tar också bort stödet för
  Android 4](https://github.com/tuskyapp/Tusky/issues/476).

* **[Simple
  Dilbert](https://f-droid.org/packages/com.mareksebera.simpledilbert/)**
  [uppdaterades](https://github.com/smarek/Simple-Dilbert/blob/HEAD/CHANGELOG.md)
  till 4.6 med en uppdatering till Android SDK v28 och många felrättningar.

* **[Transportr](https://f-droid.org/packages/de.grobox.liberario/)**
  [uppdaterades](https://github.com/grote/Transportr/releases) till 2.0.3
  med följande ändringar:
  * Lägg till en genväg till vägbeskrivningssökningen i startprogrammet
  * Visa knappen för att växla start- och målpunkt i
    vägbeskrivningssökningen (tack ByteHamster!)
  * Visa inte längre sökresultat ovanpå låsskärmen
  * Lägg till persisk översättning (tack Reza!)
  * Lägg till kinesisk översättning för Taiwan (tack Gerrit!)
  * Rätta inmatningen av hem- och arbetsplats i det mörka temat
  * Stäng av Androids automatiska ifyllning i platsvyerna

* **[Offi Directions](https://f-droid.org/packages/de.schildbach.oeffi/)**
  [uppdaterades](https://gitlab.com/oeffi/oeffi/raw/HEAD/oeffi/CHANGES) från
  10.1.4-aosp till 10.3.4-aosp. Skärmens högra halva bygger nu på
  OpenStreetMap, två nya regioner har tillkommit och om du håller ned en
  linjeetikett visas linjens fullständiga namn när det finns tillgängligt.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  [uppdaterades](https://gitlab.com/tom79/mastalab/tags) från 1.30.1 till
  1.31.1 med en ny inställning för batteriprofil, en indikator som visar att
  ett inlägg ingår i en tråd, möjlighet att kopiera ett Mastodon-konto till
  urklipp genom att hålla ned det och automatisk växling till offlineläge
  när internet saknas. Därutöver finns flera felrättningar och andra mindre
  gränssnitts- och användbarhetsändringar.

* {{ page.major }} **[Tower
  Collector](https://f-droid.org/packages/info.zamojski.soft.towercollector/)**
  samlar in GPS-positioner för GSM-, UMTS-, LTE- och CDMA-master och skickar
  dem till databasen OpenCellID.org. Appen
  [uppdaterades](https://github.com/zamojski/TowerCollector/releases) från
  1.22.2-fdroid till 2.0.0 med följande ändringar:
  * La till ett alternativ för att bidra till Mozilla Location Services
    (MLS).
  * Ändrade visningen av uppladdningsförloppet till procent i stället för
    delar.
  * La till nya språk: ungerska, italienska och spanska :)
  * La till ett alternativ för att rensa alla lokalt lagrade data utom
    konfigurationen.
  * La till visning av kort och långt cell-ID för LTE-nät.
  * La till databasuppdatering efter import från fil. En omstart behövs inte
    längre.
  * Rättade ett fel som gjorde att mappen inte skapades vid export av
    databasen eller inställningarna till fil.
  * Förbättrade felhanteringen.

* **[G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/)**
  [uppdaterades](https://gitlab.com/gdroid/gdroidclient/tags) från 0.2.1
  till 0.3.0 med taggar för appar som används till vanliga uppgifter och en
  ny logotyp med ett lila inslag.

* **[OSMBugs](https://f-droid.org/packages/org.gittner.osmbugs/)**
  [uppdaterades](https://github.com/ChristopherGittner/OSMBugs/blob/HEAD/CHANGELOG.md)
  från 1-1-1 till 1-1-4. Uppdateringen rättar felet ”Failed to load from
  Mapdust”, uppdaterar biblioteket för Android-annoteringar och rättar ett
  översättningsfel.

* **[OpenTopoMap Viewer](https://f-droid.org/packages/org.nitri.opentopo/)**
  uppdaterades från 1.0.2 till
  1.0.4. **[@Poussinou](https://forum.f-droid.org/u/poussinou)** skriver:
  Det här tar bort ett stort fel som fick appen att krascha när en GPX-fil
  öppnades. Nu när felet är rättat kan du enkelt visa dina spår på kartan!
  Ärendet finns
  [här](https://github.com/Pygmalion69/OpenTopoMapViewer/issues/2). Jag vet
  inte om den här uppdateringen är värd att nämna, men utvecklaren rättade
  felet väldigt snabbt och skapade genast en tagg för en ny utgåva. Det var
  imponerande. Jag älskar utvecklare som gör så!

* **[Your local
  weather](https://f-droid.org/packages/org.thosp.yourlocalweather/)**
  [uppdaterades](https://raw.githubusercontent.com/thuryn/your-local-weather/HEAD/CHANGELOG)
  från 4.4.6 till 4.4.10. Uppdateringen rättar en krasch när platsen inte
  har ändrats, byter OpenStreetMap-API:et från HTTP till HTTPS och
  innehåller några översättningsändringar.

* **[ToGoZip](https://f-droid.org/packages/de.k3b.android.toGoZip/)** låter
  dig skicka filer, till exempel JPG-bilder eller MP3-musik, eller text,
  till exempel webbadresser, till en fördefinierad zip-fil genom
  alternativet ”Add To Zip” i Androids delningsmeny. Version 2.0.17 lägger
  till sändning, visning, redigering och borttagning av zip-filen i
  inställningsmenyn samt valfritt stöd för att automatiskt hitta undermappar
  i zip-filen.

### Borttagna appar

* **[Solitaire](https://f-droid.org/wiki/page/com.kmagic.solitaire)**
  flyttades till arkivet eftersom det inte längre underhålls och har ersatts
  av
  **[SolitaireCG](https://f-droid.org/packages/net.sourceforge.solitaire_cg/)**.
  Det senare har mognat mycket, underhålls väl och erbjuder fler funktioner
  och spel.

* **[Omnidroid](https://f-droid.org/wiki/page/edu.nyu.cs.omnidroid.app)**
  flyttades till arkivet eftersom det inte längre underhålls. Byt gärna till
  efterföljaren
  **[LibreTasks](https://f-droid.org/packages/libretasks.app/)**.

### Tips och synpunkter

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
