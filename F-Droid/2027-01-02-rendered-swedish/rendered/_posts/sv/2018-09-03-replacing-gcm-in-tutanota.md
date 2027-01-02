---
author: Ivan
authorWebsite: https://tutanota.com/blog/posts/welcome-ivan
layout: post
title: 'Så ersatte Tutanota Googles FCM med ett eget aviseringssystem'
---

Som nämndes i [Den här veckan i F-Droid 17]({{ site.baseurl
}}/2018/08/16/twif-17-the-reproducible-builds-and-encrypted-e-mail-edition.html)
finns Tutanota nu på F-Droid.

I det här särskilda inlägget berättar
[Ivan](https://tutanota.com/blog/posts/welcome-ivan) från Tutanota hur det
gick till.

Hej, jag heter Ivan och utvecklar Tutanota för att bidra till framtidens
webb, där vår rätt till privatliv respekteras. Jag anser att integritet ska
vara en grundläggande mänsklig rättighet som är tillgänglig för alla, även
för dem som saknar pengar eller tekniska kunskaper.

GCM (eller FCM som det numera heter, Firebase Cloud Messaging) är en tjänst
som ägs av Google. Vi på [Tutanota](https://tutanota.com/) använde FCM för
vår gamla Android-app. Tyvärr innehåller FCM Googles spårningskod för
analys, som vi inte ville använda. Ännu viktigare är att all aviseringsdata
måste skickas till Google för att använda FCM. Man måste också använda
Googles proprietära bibliotek. Av integritets- och säkerhetsskäl skickade vi
därför inga uppgifter i aviseringsmeddelandena i den gamla appen, vilket
användarna förståeligt nog klagade på. Push-aviseringen i den gamla appen
angav bara att ett nytt meddelande hade kommit, utan hänvisning till själva
e-postmeddelandet eller brevlådan där det hade placerats.

<!--more-->

FCM är ganska enkelt att använda, och under årens lopp har Google gjort
ändringar i Android som gjort det svårare att avstå från deras
aviseringstjänst. Om vi däremot övergav Googles tjänst skulle användarna
slippa ha Google Play-tjänster installerade på sina telefoner.

#### Utmaningen att ersätta Googles FCM

Tutanotas appar är fri programvara, och vi ville [publicera vår Android-app
på F-Droid](https://tutanota.com/blog/posts/open-source-email). Vi ville att
användarna skulle kunna använda Tutanota på alla ROM:ar och enheter utan att
kontrolleras av en tredje part som Google. Vi beslöt att ta oss an
utmaningen och bygga en egen tjänst för push-aviseringar.

När vi började utforma vårt push-system hade vi flera mål:

* det måste vara säkert
* det måste vara snabbt
* det måste vara strömsnålt

Vi undersökte hur andra (Signal, Wire, Conversations, Riot, Facebook och
Mastodon) hade löst liknande problem. Vi övervägde flera alternativ, bland
annat WebSockets, MQTT, Server Sent Events och HTTP/2 Server Push.

#### Vi ersatte FCM med SSE

Vi valde SSE (Server Sent Events) eftersom det verkade vara en enkel
lösning. Med det menar jag att det är lätt att implementera och
felsöka. Felsökning av sådant här kan vara mycket besvärlig, så den faktorn
ska inte underskattas. Ett annat argument för SSE var dess relativt låga
strömförbrukning. Vi behövde inga meddelanden från klienten till servern och
hade inget mål att ha en ständig anslutning.

#### Så vad är SSE?

SSE är ett webb-API som låter en server skicka händelser till anslutna
klienter. Det är ett relativt gammalt API som enligt min mening används för
lite. Jag hade aldrig hört talas om SSE innan jag tittade på [det federerade
nätverket Mastodon](https://joinmastodon.org/). De använder SSE för att
uppdatera flöden i realtid och det fungerar utmärkt.

Själva protokollet är mycket enkelt och liknar vanlig avfrågning. Klienten
öppnar en anslutning som servern håller öppen. Skillnaden mot traditionell
avfrågning är att vi håller anslutningen öppen för flera händelser. Servern
kan skicka händelser och datameddelanden som skiljs åt av
radbrytningar. Klienten behöver alltså bara öppna en anslutning med lång
tidsgräns och läsa strömmen i en slinga.

SSE passar våra behov bättre än WebSocket skulle göra. Det är billigare och
konvergerar snabbare eftersom kommunikationen inte är dubbelriktad. Vi har
sett flera chattappar försöka använda WebSocket för push-aviseringar, och
det verkade inte vara strömsnålt.

Vi hade redan viss erfarenhet av WebSocket och visste att brandväggar inte
tycker om keepalive-anslutningar. För att lösa det använde vi samma
tillvägagångssätt för SSE som för WebSocket. Vi skickar tomma
”hjärtslagsmeddelanden” med några minuters mellanrum. Vi gjorde intervallet
justerbart från servern och slumpade det för att inte överbelasta servern.

#### Stöd för flera konton innebär extra utmaningar

Tutanota-appen har stöd för flera konton, vilket innebar en utmaning för
oss. Vi ville bara hålla en anslutning öppen per enhet. Efter några omgångar
hittade vi en utformning som vi var nöjda med. Varje enhet har bara en
identifierare. När klienten öppnar anslutningen skickar den en lista över de
användare som den vill ta emot aviseringar för. Servern validerar listan mot
användarregistren och filtrerar bort ogiltiga poster.

Användare kan ta bort en aviseringstoken i inställningarna utan att det
påverkar andra inloggningar på enheten. Dessutom behövde vi bygga en
mekanism som spårar leveransen när en avisering tas emot. Vi upptäckte
tyvärr att servern inte kan upptäcka när en anslutning bryts, så vi behövde
skicka bekräftelser från klienten.

För att ta emot aviseringar utnyttjar vi Androids funktioner. Vi kör en
bakgrundstjänst som håller anslutningen till servern öppen, ungefär som
FCM-processen. En annan svårighet var Doze-läget som infördes i Android
M. Doze aktiveras efter en period av inaktivitet och hindrar bland annat
bakgrundsprocesser från att komma åt nätverket. Det hindrar förstås vår app
från att ta emot aviseringar.

För att minska problemet ber vi användarna undanta vår app från
batterioptimeringen. Det fungerade ganska bra. Ett liknande problem, som
saknar koppling till Doze, är tillverkarspecifik batterioptimering. För att
förlänga batteritiden aktiverar telefontillverkare som Xiaomi strikt
batterioptimering som standard. Användarna kan som tur är stänga av den, men
vi måste förklara det bättre.

Ett annat problem orsakades av ändringarna i Android O. En av dem är
begränsningar för bakgrundsprocesser. Om appen inte är synlig för användaren
stoppas dess bakgrundsprocesser och du kan inte starta nya.

Först trodde vi att vi kunde lösa det genom att visa en beständig avisering
med lägsta prioritet, synlig i aviseringspanelen men inte i
statusfältet. Det fungerade inte i Oreo. Om du försöker starta en
bakgrundstjänst med lägsta aviseringsprioritet höjs prioriteten, så att
aviseringen alltid syns. Dessutom visar systemet en annan beständig
avisering med texten ”App X använder batteri”.

Vi tänkte först förklara hur användarna kunde dölja dessa beständiga
aviseringar, men det gav en dålig användarupplevelse, så vi behövde en
bättre lösning. Vi använde Androids jobbmekanism för att starta tjänsten
regelbundet, minst var femtonde minut, och försökte också hålla den vid liv
efteråt. Vi håller inte själva några WakeLocks – det sköter systemet. Vi
kunde helt slopa de beständiga aviseringarna. Även om aviseringarna ibland
har en liten fördröjning kommer de alltid fram och e-posten finns
tillgänglig direkt.

Till slut krävdes en del arbete, men det var helt klart värt det. Vår nya
app är fortfarande i beta, men tack vare icke-blockerande in- och utmatning
har vi kunnat upprätthålla tusentals samtidiga anslutningar utan
problem. Våra användare behöver inte längre Google Play-tjänster. Nu kan
alla äntligen [hämta Tutanota-appen på
F-Droid](https://f-droid.org/packages/de.tutao.tutanota/). Systemet
kombinerar nu god strömeffektivitet med hög hastighet.

#### En sista tanke. Alla användare borde kunna välja en ”aviseringstjänst” för varje app

Vore det inte bra om användaren bara kunde välja en leverantör av
push-aviseringar i telefonens inställningar och operativsystemet skötte alla
dessa svåra detaljer? Då skulle varje app som inte vill kontrolleras av
plattformsägaren slippa uppfinna systemet på nytt. Kommunikationen mellan
appen och appservern skulle kunna krypteras från ände till ände. Det finns
ingen egentlig teknisk svårighet i det, men så länge våra system
kontrolleras av stora aktörer som inte tillåter det måste vi lösa det
själva.
