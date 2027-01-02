---
author: Coffee
authorWebsite: https://open.source.coffee
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
layout: post
title: 'TWIF 22 – serverupplagan'
---

Den här veckan i F-Droid 22, vecka 38, 2018 <a href="{{ site.baseurl }}/feed.xml"><img src="{% asset Feed-icon-16x16.png %}" alt="Flöde"></a>

I det här numret är byggservern redo att uppgraderas till Stretch, SET-antifunktionen har ett fel, basboxbilder finns på nätet, fdroiddata har fina diagram, Rocket.Chat har äntligen kommit med och 68 appar har uppdaterats, däribland Mastalab.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Uppgraderingen av byggservern till _Debian Stretch_ närmar sig

**[@uniqx](https://forum.f-droid.org/u/uniqx)** stora uppdatering av byggservern till Stretch har slagits samman och validerats på [jenkins.debian.net](https://jenkins.debian.net/job/reproducible_fdroid_build_apps/). **[@CiaranG](https://ciarang.com)** har meddelat att han är redo att uppdatera, så snart kommer den till vår produktionsbyggserver! Det här är en _enorm_ uppgradering som vi har arbetat mot länge. När den är på plats blir det enklare att lägga till appar med mindre komplicerade recept och att ta med fler appar som vi tidigare inte kunnat bygga.

#### Fel i antifunktionen SET

Vi har fått många rapporter om att olika appar plötsligt fått en mystisk
antifunktion med namnet ”SET”, ibland till och med flera! Det är ett misstag
och den ska inte finnas där. Vi känner nu väl till felet, så tack för alla
rapporter. ;) Rättningen är testad och väntar bara på att tas i drift. Du
kan läsa om detaljerna i [ärende
565](https://gitlab.com/fdroid/fdroidserver/issues/565).

#### Basboxbilder på Vagrants servrar

Nu finns några [färdigbyggda
basavbildningar](https://app.vagrantup.com/fdroid/) som du kan prova!
Vagrant står vänligt nog för värdskapet, och bilderna bör göra det mycket
enklare att sätta upp en egen byggserver.

#### Statistik för Fdroiddata

**[@\_hc](https://forum.f-droid.org/u/hans)** har gjort några [fina diagram](https://fdroid.gitlab.io/fdroiddata/) som du kan titta på! Det är en visualisering av vårt [fdroiddata](https://gitlab.com/fdroid/fdroiddata), som innehåller alla våra appmetadata. Det är intressant att antalet nya filer har ökat stadigt samtidigt som det totala antalet incheckningar per år faktiskt har minskat. Enligt **[@\_hc](https://forum.f-droid.org/u/hans)** kan det betyda att vi har blivit effektivare.

Det är schemalagt att uppdateras en gång i veckan.

#### Nya appar

* **[Rocket.Chat](https://f-droid.org/packages/chat.rocket.android/)** är
  med! Vi nämnde det kort i [TWIF 16]({% post_url
  2018-08-10-twif-16-the-note-taking-todo-text-editor-edition
  %}#community-news), och nu ger arbetet som
  **[@Bubu](https://forum.f-droid.org/u/Bubu)** lagt ned resultat trots att
  han har semester.

  Notera att appen just nu saknar push-aviseringar, så du måste öppna den för att se om något nytt har hänt. Utvecklarna verkar dock intresserade av att undersöka push utan [FCM](https://en.wikipedia.org/wiki/Firebase_Cloud_Messaging). De kanske kan inspireras av [Tutanotas lösning]({% post_url 2018-09-03-replacing-gcm-in-tutanota %}).

* **[Neural Network
  Simulator](https://f-droid.org/packages/com.EthanHeming.NeuralNetworkSimulator/)**:
  Utbildningsverktyg för att lära sig om beräkningsneurovetenskap och
  elektrofysiologi

* **[Aria2Android](https://f-droid.org/packages/com.gianlu.aria2android/)**:
  Med Aria2Android kan du köra aria2, en hämtningshanterare med öppen
  källkod, direkt på enheten.

* **[Syncthing-Fork](https://f-droid.org/packages/com.github.catfriend1.syncthingandroid/)**:
  Filsynkronisering

* **[BMI
  Calculator](https://f-droid.org/packages/com.github.characterdog.bmicalculator/)**:
  Enkel BMI-kalkylator

* **[Lobsters
  App](https://f-droid.org/packages/com.nikhiljha.lobstersapp/)**: En app
  för lobste.rs

* **[Checkup](https://f-droid.org/packages/community.fairphone.checkup/)**:
  En avgrening av Fairphone 2:s testapp som ändrats för att även fungera på
  andra enheter. Den låter dig testa olika komponenter i telefonen.

* **[DroidTR
  keyboard](https://f-droid.org/packages/org.droidtr.keyboard/)**:
  Inmatningsmetod för turkiskt F/Q-tangentbord

* **[Soft Sound](https://f-droid.org/packages/org.mcxa.softsound/)**: Spela
  avkopplande ljud för att sova, koncentrera dig eller hålla dig lugn.

#### Uppdaterade appar

Totalt uppdaterades **68** appar den här veckan. Här är höjdpunkterna:

* **[Activity
  Diary](https://f-droid.org/packages/de.rampro.activitydiary/)** låter dig
  logga och planera återkommande aktiviteter. I version 1.3.1 tillkom
  positionsspårning, som måste aktiveras i inställningarna och ännu inte
  används för att föreslå nästa aktivitet. Andra nyheter är ett
  cirkeldiagram för statistik, enklare pausning, högre prioritet för senast
  avslutade aktiviteter, förbättrad sökning och flera felrättningar.

* **[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/)** låter dig
  skicka end-to-end-krypterad e-post till vem som helst med ett tryck på
  skärmen. Version 3.37.1 kommer ihåg ditt språkval för externa mottagare,
  stöder kortkommandon för ”avbryt” och ”bekräfta” i dialogrutor och
  innehåller många felrättningar.

* {{ page.featured }}
  **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)** går
  på högvarv den här veckan med fyra versioner! Version 1.13.3 stöder
  [Trunks](https://communitywiki.org/trunk) API, som låter dig följa många
  användare i en kategori med några få tryck. Perfekt för nybörjare. Andra
  nya funktioner är följande:
  * Anpassa aviseringsljudet
  * Egna emojier i huvudmenyn
  * Visa automatiskt dolt medieinnehåll (avstängt som standard)
  * Håll ned knappen för att skriva ett inlägg för att välja ett annat konto
  * Kompakt läge är nu standard
  * Knappen för att följa en instans kan döljas
  * Förbättrad användarupplevelse med mer text

* **[Markor](https://f-droid.org/packages/net.gsantner.markor/)** 1.2.0 har
  släppts. Din favorit bland [Markdown](https://commonmark.org)-redigerare
  och uppgiftsappar har nu startikoner för att öppna LinkBox, ToDo och
  QuickNote direkt, en lista över populära filer, en virtuell mapp för
  populära och senast använda filer, kontextmedveten projektsökning,
  förhandsgranskning av innehållsförteckningar och KaTeX-matematik samt
  förbättrad Markdown-konvertering, särskilt tolkning av GFM-liknande
  tabeller och understrukna h1-rubriker. Läs om fler förbättringar i
  [blogginlägget](https://gsantner.net/blog/android/2018/09/18/markor-release-v1.2.html).

* **[LTE Cleaner
  (FOSS)](https://f-droid.org/packages/theredspy15.ltecleanerfoss/)** fick
  stora uppdateringar den här veckan, från 2.3 till 3.1.0 på fem versioner!
  Nyheterna omfattar ett alternativ för rensning med ett tryck, enklare
  filterinställningar, ett ”aggressivt filter”, stöd för traditionell
  kinesiska och många mindre ändringar och felrättningar.

* **[WaveUp](https://f-droid.org/packages/com.jarsilio.android.waveup/)**:
  ”Vinka bara med handen över telefonens närhetssensor för att slå på
  skärmen.” Version 2.2.0 innehåller interna ändringar, bland annat en
  övergång till Kotlin och uppdateringar av några beroenden.

#### Borttagna appar

* **[Dental
  Sounds](https://f-droid.org/wiki/page/de.naturalnet.zahnarztgeraeusche)**
  flyttades till arkivet [på upphovspersonens
  begäran](https://gitlab.com/fdroid/fdroiddata/merge_requests/3668),
  eftersom appen inte underhålls.

* **[PSLab](https://f-droid.org/wiki/page/org.fossasia.pslab)** flyttades
  till arkivet eftersom den har ersatts av
  **[PSLab](https://f-droid.org/packages/io.pslab/)**.

#### Tips och synpunkter

Har du viktiga appuppdateringar som vi borde skriva om? Skicka dina tips via
[Mastodon](https://joinmastodon.org)! Skicka dem till
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** och kom ihåg
att tagga med **[#TWIF](https://floss.social/tags/twif)**. Du kan också
använda [tråden för
TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread) på
forumet. Sista tidpunkt för bidrag till nästa TWIF är **torsdag** kl. 12.00
UTC.

Allmänna synpunkter kan också skickas via Mastodon. Om du vill prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet](https://forum.f-droid.org/)**.
