---
author: eighthave
layout: post
title: 'Förtroende, integritet och fri programvara'
---

Vi hyser alla stort förtroende för våra enheter, och allt fler delar av våra
liv sköts via telefoner och bärbara datorer. Kommunikation som vi skickar
till varandra innehåller några av de känsligaste uppgifter vi förmedlar med
våra enheter. Det känns privat att använda enheterna. Om ingen tittar på
skärmen verkar det som om ingen annan heller kan se vad vi gör. Tyvärr är
verkligheten den motsatta. Våra mobila enheter är fulla av spårare och
spionprogram, oavsett om vi märker dem eller inte. Trycket att lägga in
bakdörrar ökar. De flesta förlitar sig fortfarande på proprietär programvara
för sina känsligaste uppgifter.

Under de senaste tio åren har användbara metoder för ett starkt
integritetsskydd utvecklats enormt. Tidigare krävde end-to-end-kryptering
djupa tekniska kunskaper (tänk på PGP för e-post), men nu använder över en
miljard människor den dagligen. Öppna plattformar och fri programvara ger
oss kontroll över vad som händer på våra datorer och möjlighet att granska
exakt vad programvaran gör med våra privata uppgifter. [Reproducerbara
byggen](https://reproducible-builds.org) verkade för några år sedan vara
slöseri med tid, men är nu en nödvändig byggsten för tillförlitliga
system. F-Droid-gemenskapen har satt ihop alla dessa delar till ett komplett
distributionssystem där källkoden är den enda del man behöver lita på.

För att göra detta tydligare kan vi jämföra med att köpa färdiglagad
mat. Ingredienserna måste stå på förpackningen. Vi litar på att
ingrediensförteckningen stämmer med innehållet. Fri programvara med öppen
källkod fungerar på ungefär samma sätt. Källkoden är ett mycket detaljerat
recept som ger den körbara binärfil som datorns kretsar faktiskt
kör. Föreställ dig nu ett robotkök som följer recepten exakt och ger precis
samma resultat varje gång, och en enkel kemisats som visar om två tuggor är
exakt lika. Den som läser receptet vet vad maten innehåller. Robotköket kan
inspekteras för att säkerställa att det följer receptet strikt. Maten kan
testas över tid för att kontrollera att köket faktiskt lagar exakt samma mat
varje gång. Då kan man lita på att receptet och robotköket tillsammans bara
använder ingredienserna i förteckningen. Vem som helst kan använda
kemisatsen för att kontrollera att innehållet i den egna förpackningen
stämmer med andras.

Det här är vad F-Droid nu kan göra, fast för programvara i stället för
mat. Kemisatsen används vid varje installation av en app, och resultatet
jämförs med vad F-Droids byggdator såg när den skapade binärfilen. Det är
alltså i själva verket mycket lättare att verifiera än exemplet ovan.


## Närmare granskning av detaljerna

Fri programvara, granskade protokoll, kodgranskning, reproducerbara byggen
och rätt maskinvara är de ingredienser som krävs för ett verkligt
tillförlitligt system.

En helhetslösning för tillförlitlig databehandling är nu inom räckhåll. Fri
programvara har länge varit ett krav för programvara man kan lita på. Det
finns tillförlitliga metoder för end-to-end-kryptering, från [Briars
protokoll](https://code.briarproject.org/briar/briar/wikis/A-Quick-Overview-of-the-Protocol-Stack)
till [Signals
protokoll](https://en.wikipedia.org/wiki/Signal_Protocol). Reproducerbara
byggen gör att binärfiler entydigt kan kopplas till källkoden. Riktiga
avstängningsknappar ger användaren full kontroll över när funktioner är
aktiverade. Fria maskinvarukonstruktioner låter oss granska ritningarna som
används för att bygga våra enheter.

F-Droids ekosystem tillhandahåller nu de delar som behövs för tillförlitlig,
verifierbar programvara: * Fri programvara * Reproducerbara byggen * Öppen,
granskad kryptografi
    
Alla dessa delar har tillämpats och bevisats i flera appar, varav vissa
redan använder flera tekniker. För att en app ska kunna erbjuda ett
tillförlitligt integritetsskydd måste alla användas.

* 100 % fri programvara: Briar, Bitcoin Wallet, [Die Tageszeitung (TAZ)]({{
  site.baseurl }}/packages/de.thecode.android.tazreader), Tutanota
* Öppen, granskad kryptografi helt i klientprogramvaran: Briar, Bitcoin
  Wallet, Tutanota
* Reproducerbara byggen: Briar, Bitcoin Wallet, F-Droid, [F-Droid Privileged
  Extension](https://verification.f-droid.org/org.fdroid.fdroid.privileged_2080.apk.json),
  [Nextcloud](https://verification.f-droid.org/com.nextcloud.client_10040299.apk.json),
  Öffi och [fler](https://verification.f-droid.org/verified.html).
* Kodsignering och distribution baserad på reproduktion av utvecklarens
  bygge: Briar, Bitcoin Wallet

Tor Browser för Android kommer [snart att
släppas](https://trac.torproject.org/projects/tor/ticket/27539) med F-Droids
[reproducerbara process]({{ site.baseurl }}/docs/Reproducible_Builds). Det
innebär att appen skickas in till F-Droid med enbart källkoden och
utvecklarens egen signatur från de APK-filer som utvecklaren byggt. F-Droid
publicerar alltså bara APK-filer som byggts från källkod i infrastrukturen
på _f-droid.org_ och vars signatur motsvarar den för APK-filen som
utvecklaren byggde i sin infrastruktur.

Andra projekt som Signal håller med om att [reproducerbara byggen är
viktiga](https://signal.org/blog/reproducible-android/), men Signals
APK-filer är inte reproducerbara. Bara Java-delen är reproducerbar. Det
betyder att C/C++-koden inte är reproducerbar, och det är där det är lättast
och effektivast att lägga in kod som utnyttjar sårbarheter.

Det finns också andra frågor som berör en mycket större del av Android-apparna, nämligen verktygen och insticksmodulerna som används för att bygga apparna samt tredjepartsbiblioteken som nästan alla appar numera innehåller. _Gradle_ är det officiella byggsystemet, och många projekt använder _Gradle_-insticksmoduler i byggprocessen. _Gradle_ är fri programvara, men många av insticksmodulerna är det inte.

F-Droid har arbetat med Debians team för [Android
Tools](https://wiki.debian.org/AndroidTools) och
[Java](https://wiki.debian.org/Teams/JavaPackaging) för att paketera så
många av de nödvändiga byggverktygen som möjligt och få dem att [byggas
reproducerbart](https://tests.reproducible-builds.org/debian/unstable/amd64/pkg_set_maint_pkg-android-tools-devel.html)
som en del av Debian. F-Droid Privileged Extension tar reproducerbara byggen
ett steg längre. Det byggs med Debian Android Tools-paketen utan externa
beroenden.

Den sista stora delen är tredjepartsbiblioteken som _Gradle_ gör så enkla
att inkludera. Biblioteksförråden _JCenter_ och _Maven Central_ kräver att
en motsvarande källkods-JAR laddas upp för varje utgåva, men ingenting
kontrollerar att den faktiskt motsvarar den binära
JAR-filen. Android-bibliotek i AAR-format är dessutom ganska vanliga, och
för dem finns inget sådant krav på motsvarande källkod.

## Maskinvaran spelar också roll

Rätt maskinvaruplattform är också nödvändig.

Möjligheten att lägga in bakdörrar i maskinvara innebär att vi behöver samma
saker där som för programvara, nämligen fritt och öppet
konstruktionsunderlag, reproducerbarhet, offentliga granskningar och
tillförlitliga konstruktioner. Tyvärr ligger maskinvaran mycket längre efter
än programvaran på dessa områden. Men det pågår mycket lovande arbete:

* [En mobil enhet som inte kräver någon proprietär programvara
  alls](https://puri.sm/posts/librem5-solving-the-first-fsf-ryf-hurdle/)
* [Chiptillverkning med öppen källkod](https://libresilicon.com/)
* [Fria processorritningar i fri
  maskinvara](https://riscv.org/2018/05/microsemi-and-sifive-launch-hifive-unleashed-expansion-board-enabling-linux-software-and-firmware-developers-to-build-risc-v-pcs-for-the-first-time/)
* [Fria ritningar för bärbara
  datorer](https://spectrum.ieee.org/consumer-electronics/portable-devices/novena-a-laptop-with-no-secrets)


## Steg du kan ta redan nu

[Fairphone
Open](https://code.fairphone.com/projects/fp-osos/user/fairphone-open-source-os-installation-instructions.html)
erbjuder Android med fri programvara och inbyggt F-Droid med fullt stöd från
maskinvarutillverkaren. Maskinvarusäkerhet kan uppnås med surfplattor utan
basbandsprocessor och modifierade Moto G. Purisms [Librem
5](https://puri.sm/products/librem-5/) med en isolerad GSM-basbandsprocessor
som kan stängas av med en fysisk strömbrytare är på väg.

Verktygen finns i F-Droid för att alla apputvecklare ska kunna ge användarna
binärfiler de fullt ut kan lita
på.
[Briar](https://blog.grobox.de/2018/building-briar-reproducible-and-why-it-matters/)
och Bitcoin Wallet var först med att uppfylla alla kriterier när de fick
reproducerbara byggen i
F-Droid.
[Tutanota](https://f-droid.org/2018/09/03/replacing-gcm-in-tutanota.html),
Conversations, Die Tageszeitung (TAZ), Nextcloud, Riot, Kontalk och många
andra är helt fria och byggs från källkod av F-Droid. Andra som Firefox,
Wire och Zom är nära, och förhoppningsvis kan de mer fullständiga exemplen
inspirera dem att gå i rätt riktning. F-Droid binder samman dessa
delar. F-Droid-gemenskapen är redo att hjälpa alla projekt vidare till nästa
steg mot tillförlitlig databehandling.
