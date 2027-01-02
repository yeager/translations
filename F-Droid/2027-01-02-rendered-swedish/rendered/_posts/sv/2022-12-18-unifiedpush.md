---
author: 'UnifiedPush Team'
authorWebsite: https://unifiedpush.org
layout: post
title: 'UnifiedPush – ett decentraliserat protokoll för pushnotiser med öppen källkod'
---

En modern Android-telefon är beroende av en rad tjänster, från appbutiker
och kalendrar till meddelanden och pushnotiser. De flesta har öppna
alternativ, men hittills har det enda alternativet för pushnotiser varit
Googles proprietära tjänst *Firebase Cloud Messaging* (FCM). **UnifiedPush
är ett nytt alternativ som gör att du kan få pushnotiser utan att vara
bunden till ett enda företag**.

Pushnotiser är viktiga för moderna mobiler eftersom de låter appar
kommunicera med användarna i realtid även när apparna inte används
aktivt. Beroendet av Googles pushnotiser väcker frågor om personlig
integritet och oberoende. Det proprietära FCM-biblioteket kan inte ingå i
F-Droids appar och kräver Googles tjänster. Därför använder appar med fri
källkod ofta en ständig direktanslutning mellan appen och servern som
alternativ.


## Begränsningarna med direkta anslutningar mellan appar och servrar

Även om det är tekniskt möjligt för varje app att ansluta till sin egen
server och ta emot notiser direkt finns det flera skäl till att detta kan
vara opraktiskt eller ineffektivt.

Att upprätta och upprätthålla en direktanslutning mellan en app och en
server kan kräva mycket resurser och belasta enhetens batteri, processor och
nätverk.

* För att minimera resursbelastningen försöker operativsystemet (OS) pausa
  appar som inte används aktivt. Om varje app aktivt upprätthåller en
  serveranslutning kan operativsystemet dock inte pausa dem.
* Om flera appar kontaktar sina egna servrar med olika intervall kan det
  hindra enheten från att gå in i ett strömsnålt viloläge och tömma
  batteriet snabbare.
* Genom att ge en särskild app möjlighet att upprätta anslutningar med hög
  prioritet minskar man dessa problem. Operativsystemet kan då effektivt
  pausa andra appar och gå i vila, vilket sparar resurser och batteri.
* Som utvecklare kan det vara både komplicerat och tidskrävande att hantera
  bakgrundstjänster och optimera anslutningar. Med en tjänst för pushnotiser
  kan du överlåta ansvaret till en särskild app och koncentrera dig på andra
  delar av din app.

## Hur kommer jag igång med UnifiedPush som användare?

Appar med stöd för UnifiedPush kan ta emot notiser via en särskild
UnifiedPush-app som upprätthåller en enda serveranslutning för alla
notiser. Vi kallar denna ”UnifiedPush-app” för en *distributör*. Den
distribuerar pushnotiser till andra appar på enheten. Du kan välja vilken
distributör du vill använda, själv driva serverdelen eller till och med
skapa en egen. Mer information finns i [den fullständiga
listan](https://unifiedpush.org/users/distributors/) över distributörer.

För att använda UnifiedPush i en app som stöder det måste du installera och
konfigurera din distributör. Du kan använda
[UP-Example](https://f-droid.org/packages/org.unifiedpush.example/) som en
enkel testapp.

![En animerad SVG-bild som visar hur alla distributörer och appar kan bytas ut och ändå fungera tillsammans via UnifiedPush-protokollet]({% asset posts/2022-12-18-unifiedpush/animation-options.svg %})  
*Alla distributörer är kompatibla med alla appar*

### Kortfattat för Android

Det enklaste sättet att konfigurera UnifiedPush med en [app som stöder
det](https://unifiedpush.org/users/apps/) är följande:

1. Installera Android-appen [ntfy](https://ntfy.sh/#subscribe-phone). Det är
   din distributör.
2. Öppna den och stäng av batterioptimeringen för den.
3. Aktivera UnifiedPush i appen. Den identifierar ntfy automatiskt. (Steget
   beror på appens gränssnitt.)


![En skärmbild av distributörsväljaren med Gotify-UP, Google Services, ntfy, UP-FCM Distributor, NextPush och NoProvider2Push]({% asset posts/2022-12-18-unifiedpush/distributor-selection.png %}){: style="max-height:50%;" }  
_När flera distributörer är tillgängliga (ja, jag vet att jag har för många
:P) kan du välja mellan dem. Om det bara finns en väljs den automatiskt._

## Hur lägger jag som utvecklare till stöd för UnifiedPush i min app?

För att lägga till stöd för UnifiedPush i din app måste du först se till att
servern är kompatibel med UnifiedPush. Den måste kunna skicka notiser till
olika slutpunkter, alltså webbadresser som pekar på olika servrar som
användarna använder. Om appen använder en gateway för Googles pushnotiser
kan du göra den kompatibel med UnifiedPush genom att ändra gatewayen.

På mobilsidan måste appen kontrollera vilka distributörer som finns
installerade på användarens enhet när användaren aktiverar
UnifiedPush. Appen bör sedan be användaren välja vilken distributör som ska
användas. Därefter kan appen registrera sig hos distributören.

Den valda distributören skickar då en ny slutpunkt som appen ska
vidarebefordra till sin server. Sedan förbereder sig appen för att ta emot
data som skickas till slutpunkten genom att registrera en Android
BroadcastReceiver. Den tar hand om meddelandena från din server, ofta en
signal om att hämta notiserna.

Det är viktigt att registrera appen hos den valda distributören varje gång
appen startar, ifall appen och distributören har kommit ur synk. Om appen
får samma slutpunkt igen behöver den inte registrera den på nytt.

Biblioteket för UnifiedPush hanterar det mesta av detta. Mer detaljerade
instruktioner finns på [vår
dokumentationswebbplats](https://unifiedpush.org/developers/android/).

Om du behöver hjälp med att implementera UnifiedPush i din app svarar vi
gärna på frågor i vår
[Matrix-chatt](https://matrix.to/#/#unifiedpush:matrix.org).

*Obs! Det här blogginlägget fokuserar på Android. Instruktioner för att lägga till stöd för UnifiedPush i en Linux-app finns [på vår webbplats](https://unifiedpush.org/developers/go_c/).*

## Hur fungerar UnifiedPush rent tekniskt?

I grunden är UnifiedPush en specifikation som består av två delar:

* På enhets- eller klientsidan definierar den ett programmeringsgränssnitt
  (API) som låter **vilken slutanvändarapp som helst** (till exempel din
  meddelandeapp) kommunicera med **vilken distributörsapp som helst** (ntfy,
  NextPush med flera).
* På serversidan beskriver gränssnittet hur **appservern** (en
  Matrix-hemserver, en Mastodon-instans eller liknande) skickar meddelanden
  till **pushservern** (en ntfy-server, Nextcloud-server med mera).

Våra klientbibliotek och referensproxyservrar hjälper till att implementera
specifikationens båda delar, klient- respektive serversidan.

För att få en UnifiedPush-slutpunkt (en webbadress som ger rätt att skicka
notiser till slutpunkten) registrerar sig slutanvändarappen hos
UnifiedPush-distributören, som har en ständig anslutning till
pushservern. Vid registreringen ger distributören appen en unik webbadress
som pekar på pushservern. Appklienten skickar sedan slutpunktens adress till
appservern.

När appservern behöver skicka ett pushmeddelande till slutanvändarappen
skickar den meddelandet till pushservern med en enkel HTTP
POST-begäran. Pushservern vidarebefordrar sedan meddelandet till
distributören, som levererar det till slutanvändarappen.

En viktig egenskap hos UnifiedPush är att kommunikationen mellan pushservern
och distributören inte är specificerad. Därför kan man använda en rad olika
tekniker, till exempel WebSockets, Server-Sent Events, XMPP, rå TCP eller
till och med SMS, beroende på vad som fungerar bäst för användaren.

![En animerad SVG-bild som visar hur ett meddelande går genom alla steg i
UnifiedPush, från appservern till pushservern och vidare till
distributörsappen på telefonen och slutanvändarappen, som sedan vaknar och
visar en Android-notis]({% asset
posts/2022-12-18-unifiedpush/animation-flow.svg %})

Distributören använder plattformsspecifika mekanismer för
interprocesskommunikation, till exempel Broadcast Intents på Android eller
D-Bus på Linux, för att väcka appen och låta den hantera
pushmeddelandet. Appen kan sedan behandla data och avgöra om en notis ska
visas utifrån innehållet. Det är viktigt att komma ihåg att UnifiedPush inte
visar användarsynliga notiser, utan bara levererar data till appen. Appar
kan därför erbjuda notisfunktioner på olika plattformar utan att UnifiedPush
eller servern behöver vara inblandade.

Om appservern saknar inbyggt stöd för UnifiedPush kan en pushgateway
omvandla appspecifika notiser till UnifiedPush-serverns protokoll. Vissa
populära pushgateways, till exempel den för Matrix, är direkt integrerade i
pushservrar för att förenkla egen drift. I sällsynta fall används även
omskrivningsproxyservrar när pushservern saknar stöd för UnifiedPush, till
exempel när FCM-distributören skickar UnifiedPush över FCM.

![En stillbild som visar hur alla komponenterna ovan är länkade till
varandra]({% asset
posts/2022-12-18-unifiedpush/detailed-component-diagram.png %})
_Pushleverantör = pushserver_

## Kompatibilitet mellan UnifiedPush och WebPush

Nu kanske du undrar över en sak: WebPush (RFC 8030). WebPush är den öppna
standard som webbläsare använder för sina pushnotiser. Det glädjande är att
UnifiedPush är kompatibelt med WebPush … för det mesta.

I princip bör appservrar som stöder WebPush men *inte behöver dess
avancerade funktioner* och *inte begränsar pushmeddelanden till enbart
välkända WebPush-servrar* (de från webbläsartillverkarna) fungera
problemfritt med UnifiedPush-leverantörer. Vi arbetar med lösningar för
bättre och stabilare stöd för WebPush.

## Framtidsplaner

* Ju fler appar som börjar använda UnifiedPush, desto mer användbart blir
  det. Många Matrix- och Mastodon-appar har redan stöd för UnifiedPush. Vi
  arbetar också för att versioner med öppen källkod av populära appar som
  Telegram och Signal ska få stöd för UnifiedPush.
* Bättre stöd för WebPush bidrar också till att fler appar kan använda
  UnifiedPush. Vi arbetar för bättre WebPush-kompatibilitet med UnifiedPush.
* Hur vore det med inbyggda distributörer i anpassade Android-ROM:ar som
  Lineage OS eller /e/OS (murena)? Deras stöd skulle kunna påskynda
  införandet av UnifiedPush betydligt i gemenskapen av Android-användare som
  valt bort Googles tjänster.
* Linux-plattformar kan också dra nytta av UnifiedPush. En förbättrad
  Linux-specifikation och bredare användning kan ge längre batteritid och
  snabbare svarstider.
* Eftersom UnifiedPush är så flexibelt skulle vissa plattformar kunna bli
  ännu effektivare genom att köra distributören på strömsnål maskinvara,
  exempelvis i modemet eller på en strömsnål kärna medan telefonen sover.

---

Om du använder en Matrix- eller Mastodon-app eller någon av de andra
[apparna med stöd](https://unifiedpush.org/users/apps/) på Android finns det
alltså goda chanser att du kan använda UnifiedPush för att få pushnotiser
utan att vara beroende av Google. Du kan börja använda UnifiedPush redan i
dag genom att installera [ntfy](https://ntfy.sh/#subscribe-phone) eller
[välja en annan distributör](https://unifiedpush.org/users/distributors/).

Om du är apputvecklare och vill att din app ska kunna ta emot pushnotiser
när den installerats från F-Droid, så att användarna får en oberoende
infrastruktur som de själva kan driva, kan du titta närmare på UnifiedPush
och gärna [prata med oss](https://matrix.to/#/#unifiedpush:matrix.org) om du
har frågor!

