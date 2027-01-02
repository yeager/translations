---
author: marcprux
layout: post
title: 'F-Droid och Googles dekret om utvecklarregistrering'
---

Under de senaste [15 åren](https://f-droid.org/2025/09/04/twif.html) har
F-Droid varit en trygg och säker plats där Android-användare världen över
kan hitta och installera fria program med öppen källkod. Skillnaden mot de
kommersiella appbutikerna, där Google Play är den främsta, är slående. De är
en grogrund för spionprogram och bedrägerier och gör skamlöst reklam för
appar som utnyttjar sina användare genom att försöka tjäna pengar på deras
uppmärksamhet och samla in deras privata uppgifter med alla till buds
stående medel, däribland [vilseledning och manipulativ
design](https://techcrunch.com/2025/02/13/spyware-maker-caught-distributing-malicious-android-apps-for-years).

F-Droid fungerar annorlunda. Det distribuerar appar som har kontrollerats
för att _tillvarata_ användarens intressen, snarare än
distributörernas. F-Droid fungerar enkelt. När en utvecklare skapar en app
och publicerar källkoden granskar F-Droids team den för att säkerställa att
den har helt öppen källkod och saknar odokumenterade
[__antifunktioner__](https://f-droid.org/docs/Anti-Features/) som annonser
och spårare. När appen har godkänts kompilerar och paketerar F-Droids
byggtjänst den för distribution. Paketet signeras sedan antingen med
F-Droids kryptografiska nyckel eller, om bygget är
[reproducerbart](https://f-droid.org/docs/Reproducible_Builds/), kan det
distribueras med en signatur skapad med den ursprungliga utvecklarens
privata nyckel. På så sätt kan användarna lita på att en app som
distribueras via F-Droid är den som byggts från den angivna källkoden och
att den inte har manipulerats.

Vill du ha en väderapp som inte [skickar uppgifter om varje
förflyttning](https://www.howtogeek.com/884233/your-weather-app-is-spying-on-you-heres-what-to-do/#why-are-weather-apps-such-a-privacy-nightmare)
till en skum dataförmedlare? Eller en kalenderassistent som inte [suger åt
sig dina privata
uppgifter](https://www.eff.org/deeplinks/2025/01/online-behavioral-ads-fuel-surveillance-industry-heres-how)
till ett annonsnätverk? F-Droid hjälper dig. Precis som dagsljus är det
bästa desinfektionsmedlet mot korruption är öppen källkod det bästa skyddet
mot programvara som motverkar användarens intressen.

### Googles åtgärd för att stoppa fri appdistribution

Framtiden för detta eleganta och beprövade system sattes på spel förra
månaden, när Google ensidigt
[beslutade](https://android-developers.googleblog.com/2025/08/elevating-android-security.html)
att Android-utvecklare över hela världen måste registrera sig centralt hos
Google. Utöver en registreringsavgift och ett godkännande av Googles (icke
förhandlingsbara och ständigt föränderliga) villkor kommer Google också att
kräva att programvarans upphovspersoner [laddar upp
identitetshandlingar](https://developer.android.com/developer-verification#verify-your-identity),
inklusive statligt utfärdad legitimation, samt [räknar
upp](https://developer.android.com/developer-verification#register-your-apps)
alla unika ”appidentifierare” för varje app som den registrerade utvecklaren
ska distribuera.

F-Droid-projektet kan inte kräva att utvecklare registrerar sina appar hos
Google, men vi kan samtidigt inte ”ta över” appidentifierarna för de appar
med öppen källkod som vi distribuerar. Det skulle i praktiken innebära att
vi lade beslag på ensamrätten att distribuera dessa appar.

Om registreringskravet införs kommer det att sätta stopp för F-Droid och
andra distributionskällor för fri programvara och programvara med öppen
källkod i den form vi känner dem i dag. Världen skulle gå miste om
tryggheten och säkerheten i en katalog med tusentals appar som vem som helst
kan lita på och verifiera. F-Droids många användare skulle lämnas i sticket
utan möjlighet att installera eller ens uppdatera sina befintliga
appar. (Hur många F-Droid-användare finns det egentligen? Vi vet inte,
eftersom vi varken spårar användare eller har någon registrering. Se [”Inga
användarkonton, enligt
design”](https://f-droid.org/2022/02/28/no-user-accounts-by-design.html).)

### Säkerhetsargumentet

Även om direktinstallation av programvara, så kallad ”sideloading”, kan
anses innebära vissa inneboende risker är det fel att påstå att
centraliserade appbutiker är det enda säkra distributionssättet. Google Play
har självt [upprepade
gånger](https://www.malwarebytes.com/blog/news/2025/09/224-malicious-apps-removed-from-the-google-play-store-after-ad-fraud-campaign-discovered)
[hyst](https://www.theregister.com/2025/08/26/apps_android_malware/) skadlig
kod, vilket visar att företagens kontroll inte garanterar användarnas
skydd. F-Droid erbjuder i stället ett tillförlitligt och öppet sätt att
hantera säkerheten. Alla appar är fria och har öppen källkod. Vem som helst
kan granska koden, byggprocessen och loggarna är offentliga och
reproducerbara byggen säkerställer att det som publiceras exakt motsvarar
källkoden. Öppenheten och möjligheten att utkräva ansvar ger en starkare
grund för förtroende än slutna plattformar och låter samtidigt användarna
välja fritt. Begränsningar av direktinstallation undergräver både
valfriheten och mångfalden och motståndskraften i ekosystemet med öppen
källkod genom att samla kontrollen hos ett fåtal företag.

Dessutom är Googles påstående att utvecklarregistrering måste krävas för att
skydda mot skadlig kod missvisande, eftersom företaget redan har en mekanism
för att åtgärda skadliga appar som det upptäcker på en enhet. Tjänsten [Play
Protect](https://support.google.com/googleplay/answer/2812853), som är
aktiverad på alla Android-certifierade enheter, söker redan igenom och
inaktiverar appar som har identifierats som skadliga, oavsett varifrån de
kommer. Upplevda risker med direktinstallation kan minskas genom
användarutbildning, insyn genom öppen källkod och befintliga
säkerhetsåtgärder utan att utestängande registreringskrav införs.

Vi tror inte att säkerhet ligger bakom utvecklarregistreringen. Vi tror att
syftet är att samla makten och skärpa kontrollen över ett tidigare öppet
ekosystem.

### Rätten att köra program

Om du äger en dator bör du ha rätt att köra de program du vill på den. Det
gäller lika mycket apparna på din Android- eller iPhone-enhet som programmen
på din Linux-, Mac- eller Windows-dator eller server. Att tvinga
programvaruskapare att registrera sig centralt för att få publicera och
distribuera sina verk är lika orimligt som att tvinga författare och
konstnärer att registrera sig hos en central myndighet för att få sprida
sina kreativa verk. Det strider mot de grundläggande principerna om
yttrande- och tankefrihet som demokratiska samhällen världen över bygger på.

Genom att knyta appidentifierare till legitimationskontroller och avgifter
skapar Google en flaskhals som begränsar konkurrensen och användarnas
frihet. Företaget måste hitta en lösning som värnar användarnas rättigheter,
valfriheten och ett sunt ekosystem med konkurrens.

### Vad föreslår vi?

Tillsyns- och konkurrensmyndigheter bör noga granska Googles föreslagna
åtgärder och säkerställa att säkerhetsregler inte missbrukas för att befästa
monopol. Vi uppmanar tillsynsmyndigheterna att värna möjligheten för
alternativa appbutiker och projekt med öppen källkod att verka fritt och att
skydda utvecklare som inte kan eller vill följa utestängande
registreringskrav och lämna ut personuppgifter.

Om du är utvecklare eller användare och värnar digital frihet kan du hjälpa
till. Skriv till din [ledamot av
Europaparlamentet](https://www.europarl.europa.eu/meps/en/home), [ledamot av
USA:s
representanthus](https://www.house.gov/representatives/find-your-representative)
eller någon annan folkvald, skriv under upprop till försvar för
direktinstallation och programvarufrihet och
[kontakta](https://digital-markets-act.ec.europa.eu/contact-dma-team_en)
EU-kommissionens team för förordningen om digitala marknader (DMA) för att
förklara varför öppen distribution är viktig. När du gör din röst hörd
försvarar du både F-Droid och principen att programvara bör vara en gemensam
resurs, tillgänglig och fri från onödig företagskontroll.

