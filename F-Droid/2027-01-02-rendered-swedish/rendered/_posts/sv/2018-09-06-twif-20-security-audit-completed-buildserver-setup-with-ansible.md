---
author: Coffee
authorWebsite: https://open.source.coffee
featured: '<em style="padding: 0.15em 0.5em 0.10em; margin-right: 0.5ex; box-shadow: 0.1em 0.05em 0.1em rgba(0, 0, 0, 0.3); border-radius: 1em; color: black; background: linear-gradient(orange, yellow);">Featured</em>'
layout: post
title: 'TWIF 20 – säkerhetsgranskningen klar, byggservern sätts upp med Ansible'
---

Den här veckan i F-Droid 20, vecka 36, 2018

I det här numret är den andra säkerhetsgranskningen klar, installationen av byggservern automatiseras med Ansible och veckan bjuder på några få uppdateringar av bland annat Just Notes, Cow's Revenge och Feeel.
<!--more-->

**[F-Droid](https://f-droid.org/)** är ett [förråd](https://f-droid.org/packages/) med verifierade [fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software), en **[klient](https://f-droid.org/packages/org.fdroid.fdroid/)** för att komma åt det och ett helt ”verktygspaket för appbutiker” med allt som behövs för att skapa och driva en appbutik. Det är ett gemenskapsdrivet projekt med många bidragsgivare. Det här är deras berättelse från den gångna veckan.

#### Den andra säkerhetsgranskningen klar

För dig som har missat det kan vi berätta att [vår andra säkerhetsgranskning
klar]({% post_url 2018-09-04-second-security-audit-results %}). Alla viktiga
problem har rättats och arbetet med de återstående
pågår. **[@Tovok7](https://blog.grobox.de)** har arbetat med problem i
[Repomaker](https://gitlab.com/fdroid/repomaker) som hittades vid
granskningen, laddat upp en förhandsversion till [PyPI](https://pypi.org)
och börjat skriva
[installationsanvisningar](https://gitlab.com/fdroid/repomaker#installation).
Om du är utvecklare eller van användare tar vi gärna emot hjälp med att
testa dem.

**[@\_hc](https://forum.f-droid.org/u/hans)** skriver. <q>Vi är nöjda med resultaten, som återigen bekräftade att den centrala säkerhetsmodellen och standardrutinerna är stabila.</q> [_Läs mer_]({% post_url 2018-09-04-second-security-audit-results %}).

[Det här inlägget]({% post_url 2018-01-20-upcoming-security-audit %}) ser
tillbaka på den _första_ säkerhetsgranskningen från 2015 för dig som är
nyfiken.

#### Automatisera installationen av byggservern med Ansible

**@uniq** arbetar just nu med att automatisera installationen av [byggservern](https://gitlab.com/fdroid/fdroidserver) med [Ansible](https://en.wikipedia.org/wiki/Ansible_%28software%29). Vi har redan `makebuildserver`, men det här automatiserar allt. Du behöver bara köra `vagrant up` så får du en virtuell maskin med [fdroidserver](https://gitlab.com/fdroid/fdroidserver) konfigurerad för byggen, med en nästlad byggserver. Till skillnad från `makebuildserver` bygger detta även värdsystemet.

#### Nyheter från gemenskapen

* Öffi återvänder till Google Play Butik ([artikel på
  tyska](https://www.heise.de/newsticker/meldung/Nahverkehrs-App-Oeffi-ist-zurueck-im-Play-Store-4153880.html))
  efter att tidigare ha [kastats ut]({% post_url
  2018-07-12-this-week-in-fdroid-w28 %}) och [därefter ha fått öppen källkod
  som svar på det]({% post_url 2018-07-21-twif-13-public-transport-edition
  %}).

#### Nya appar

* **[Fit
  Notifications](https://f-droid.org/packages/com.abhijitvalluri.android.fitnotifications/)**:
  Aktivera alla aviseringar på kompatibla Fitbit-enheter

* **[ADBKeyBoard](https://f-droid.org/packages/com.android.adbkeyboard/)**:
  Virtuellt Android-tangentbord för inmatning via ADB

#### Uppdaterade appar

Den här veckan uppdaterades **24** appar. Det är med stor marginal den
lugnaste veckan sedan TWIF började. Vi känner inte till några tekniska
problem och indexet har uppdaterats regelbundet. Avmattningen verkar vara
helt naturlig.

* **[Just
  Notes](https://f-droid.org/packages/com.alaskalinuxuser.justnotes/)**
  släppte version 2.0 med rullningsbara anteckningar!

* {{ page.featured }} **[Cow's
  Revenge](https://f-droid.org/packages/org.pipoypipagames.cowsrevenge/)**
  är ett fantastiskt spel där du är en ko som rövats bort och förbättrats
  genetiskt av utomjordingar. Vem vill egentligen inte vara DEN MEST KO-IGA?
  I version 1.0.5 kan du slå på och av ljudet i inställningarna, dra nytta
  av förbättrat stöd för handkontroller, byta vapen med handkontrollens
  axelknappar och mycket mer.

* **[Feeel](https://f-droid.org/packages/com.enjoyingfoss.feeel/)** är en
  app för enkla träningsövningar hemma. Uppdateringen från 1.1 till 1.91
  lägger till flera träningspass och rättar ett fel så att appen faktiskt
  fungerar på Android 4.x och SailfishOS.

* **[Draw](https://f-droid.org/packages/com.simplemobiletools.draw/)** är en
  mycket enkel ritapp. Version 4.3.0 innehåller ett första stöd för
  zoomning, som är avstängt som standard.

* **[Mastalab](https://f-droid.org/packages/fr.gouv.etalab.mastodon/)**
  1.11.0 har släppts! Länkar till inlägg öppnar nu konversationen i appen,
  detaljerade felrapporter kan skickas via e-post, Du kan importera
  GIF-filer från Android-tangentbordet och följa instanser från
  profiler. Markdown accepteras för länkar i inlägg och mycket annat har
  ändrats. Det finns också många felrättningar och bättre stöd för Pleroma.

* **[Riot.im](https://f-droid.org/packages/im.vector.alpha/)** är en
  snabbmeddelandeapp och ett verktyg för teamsamarbete baserat på
  [Matrix](https://matrix.org)-protokollet och nätverket. Appen hoppade över
  en version på F-Droid och uppdaterades direkt till 0.8.15. Uppdateringen
  innehåller många interna kvalitetsförbättringar, en uppdaterad
  inställningsikon och aviseringslogotyp, möjlighet att skicka meddelanden
  som börjar med ett snedstreck (`/`) och automatisk escape-hantering av
  omnämnanden med smeknamn som börjar med snedstreck.

#### Tips och synpunkter

Glöm inte att skicka in era tips! Det finns alldeles för många
appuppdateringar för att hålla reda på alla och vi tar gärna emot hjälp med
att hitta de viktiga. Berätta förstås också om allt du gör som på något sätt
rör F-Droid!

Skicka tips via [Mastodon](https://joinmastodon.org) till
**[@fdroidorg@floss.social](https://floss.social/@fdroidorg)** och kom ihåg
att tagga med **[#TWIF](https://floss.social/tags/twif)**. Eller använd
[tråden för TWIF-bidrag](https://forum.f-droid.org/t/twif-submission-thread)
på forumet. Sista tid för nästa TWIF är **torsdag** kl. 12.00 UTC.

Allmänna synpunkter kan också skickas via Mastodon. Om du vill prata direkt
hittar du oss i **#fdroid** på [Freenode](https://freenode.net), i Matrix
via
[#freenode_#fdroid:matrix.org](https://matrix.to/#/#freenode_#fdroid:matrix.org)
eller på [Telegram](https://t.me/joinchat/AlRQekvjWDTuQrCgMYSNVA). Alla
dessa kanaler är sammankopplade, så välj den du föredrar. Du kan också gå
med på **[forumet](https://forum.f-droid.org/)**.
