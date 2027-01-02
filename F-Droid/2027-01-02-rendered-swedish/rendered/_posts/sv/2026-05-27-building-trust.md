---
author: EBendinelli
layout: post
title: 'Att bygga förtroende genom programvara i stället för att lita på företag'
---

## Säkerhet och integritet bygger på förtroende 

Det känns vanligtvis privat och säkert att använda våra enheter. Om ingen
annan tittar på skärmen verkar det som om ingen tittar på oss. Tyvärr är den
känslan missvisande. Appar levereras med spårare, webbplatser försöker
kartlägga användare för att rikta annonser till dem och många leverantörer
av appar och system har full insyn i hur användarna interagerar med deras
produkter. Då har vi inte ens nämnt de illasinnade aktörer som vill komma åt
dina kreditkortsuppgifter.

Även om vi känner till detta vill vi slippa tänka på våra enheters
integritet och säkerhet. Vi vill kunna lita på att systemen vi använder
skyddar oss och våra uppgifter. Precis som vi litar på att de allmänna broar
vi går över håller för trafikens vikt borde vi kunna lita på våra enheter
och vår programvara. Verkligheten ser dock annorlunda ut. Medan offentlig
infrastruktur bygger på strikta regler och föreskrifter är tekniken ett
lapptäcke av ojämnt tillämpade standarder, sammankopplade delar och
proprietära lösningar. Därför brukar vi lita på dem som *bygger* appar och
enheter. När Apple [informerar iPhone-användare om att de kan ha utsatts för
spionprogram](https://uk.pcmag.com/security/157847/apple-warns-iphone-users-about-mercenary-spyware-attack-what-to-do-if-notified)
litar användarna på att företaget talar sanning och förmedlar verklig
information. När Google säger att vårt konto är säkert och att bara vi kan
komma åt det litar vi på företaget. Hur företagen faktiskt genomför
integritets- och säkerhetsskyddet är okänt för oss. Vi litar på att de gör
det rätt.

 Men förtroende kan byggas på mycket mer än en relation till ett företag. Det kan odlas genom öppen källkod, genom att säkra och välkända protokoll används, genom reproducerbara bygg- och driftsättningsprocesser och genom den infrastruktur och hårdvara som programvaran körs på.

Tillförlitliga protokoll kan till exempel bidra till att bygga
förtroende. TLS, OAuth och Signal-protokollet är alla standarder och
protokoll som har antagits inom många branscher och som låter oss handla
säkert på nätet, ansluta säkert till våra banker eller skicka privata och
säkra meddelanden. I grunden ger de säkerhet utan att vi behöver lita på
mellanhänder. Ett krypterat Signal-meddelande kan gå genom ett dussin
servrar, men bara avsändaren och mottagaren kan läsa det.

Protokoll räcker dock inte, och förtroendet de ger kan försvagas om de
implementeras på ett ogenomskinligt sätt. När WhatsApp implementerar
Signal-protokollen måste vi fortfarande lita på företaget som bygger
produkten, trots att dess historia ger oss få skäl att göra det.
 
 > Ett exempel kan illustrera detta. I flera nyligen väckta och [ganska tvivelaktiga rättsprocesser](https://storage.courtlistener.com/recap/gov.uscourts.cand.463150/gov.uscourts.cand.463150.1.0.pdf) mot Meta hävdades att WhatsApp i själva verket inte använde totalsträckskryptering och kunde läsa användarnas meddelanden. Även om det finns starka skäl att tro att detta ingår i en smutskastningskampanj går det, eftersom WhatsApps kod är proprietär, inte att säkerställa att Signal-protokollet verkligen har implementerats korrekt och har förblivit så vid varje appuppdatering sedan Meta och Signal utförde arbetet. 
   
Protokoll är inga universalmedel som helt enkelt skapar säkerhet när de
införs och sedan inte kan brytas. På samma sätt som ett spionprogram på en
smartphone kan komma åt och föra ut klartextmeddelanden från en krypterad
app som Signal kan en apputvecklare lägga in kod som för ut meddelanden
eller privata nycklar för senare dekryptering. En del av detta kan granskas
genom att övervaka appens trafik, men det finns begränsningar.

## Vad som krävs för att bygga förtroende för infrastrukturen

Det är svårt att helt undvika att behöva lita på dem som skapar och
driftsätter programvara, men det är möjligt och önskvärt att minimera
behovet. Det känns alltid tryggare att lita på ett företag som säger ”Du
behöver inte lita på oss, du kan lita på vår säkerhet och testa den själv”
än på ett som säger ”Lita bara på oss”.

Oavsett om det gäller diskussioner om digital suveränitet eller motstånd mot
digitala monopol ger system där förtroendet är inbyggt och man inte behöver
lita på företag garantier för säkerhet och självbestämmande som knappast kan
överskattas. För mobilappar får det bland annat följande konsekvenser:

- Öppna och tillförlitliga protokoll – att bygga på säkra, väl beprövade
  grunder som gynnas av flera implementationer och stöds av en gemenskap
- Fri programvara och programvara med öppen källkod – att ge insyn som gör
  det möjligt att granska koden
- [Reproducerbara byggen](https://reproducible-builds.org/) – att
  säkerställa att det du kör är det utvecklaren släppte och att det inte har
  ändrats
- Kontroll över infrastrukturen – tillgången till den fysiska dator som
  utför själva beräkningarna är avgörande för att förhindra manipulation och
  intrång

F-Droid tillämpar många av dessa principer. [Reproducerbara
byggen](https://f-droid.org/docs/Reproducible_Builds/) har varit en central
del av den helt automatiserade utgivningen av Android-appar [sedan
2015](https://f-droid.org/en/2015/02/11/complete-reproducible-app-distribution-achieved.html).
Vi har full kontroll över
[servern](https://f-droid.org/2025/12/30/a-faster-heart-for-f-droid.html)
som bygger och publicerar appar. Vi tillämpar också en strikt
[säkerhetsmodell](https://f-droid.org/docs/Security_Model/). Det mesta av
detta körs med programvara med öppen källkod, bygger på öppna och betrodda
protokoll och gynnas av de aktiva gemenskaper som utvecklar och underhåller
dem.

I en tid då trycket ökar kring vem som äger vår infrastruktur och våra
system kan vi genom att bygga och använda verktyg som skapar förtroende
minska vårt beroende av opålitliga aktörer som på eget bevåg kan [sätta hela
ekosystem i fara](https://keepandroidopen.org/).

Att sträva efter självständighet behöver dock inte betyda
isolering. Åtgärderna kan minska vårt beroende av privata aktörer, men de
kräver ett starkt och välfungerande ekosystem med öppen källkod. Vi förlitar
oss då på gemenskaper som tillsammans bygger öppna verktyg i stället för på
företag vars egna intressen kan förändras. Om du håller med och vill stödja
F-Droids fortsatta arbete, överväg att
[donera](https://f-droid.org/en/donate/).

